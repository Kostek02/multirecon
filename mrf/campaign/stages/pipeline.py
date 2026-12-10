"""Campaign-level and per-experiment stage implementations."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS, analyse_all_metrics, load_episode_metric_values
from mrf.campaign.context import CampaignContext
from mrf.campaign.index import write_campaign_index
from mrf.campaign.live import deploy_scenario, teardown_scenario
from mrf.campaign.preflight import PreflightSuite
from mrf.campaign.stages.base import StageResult
from mrf.evaluation.export import export_experiment as export_results
from mrf.evaluation.episode_csv import write_all_episode_steps_csv
from mrf.evaluation.metrics import recompute_experiment_metrics
from mrf.evaluation.plots import generate_figures
from mrf.experiment.explanation import write_all_episode_explanations
from mrf.experiment.index import write_experiment_index
from mrf.experiment.narrative import write_all_episode_narratives
from mrf.experiment.runner import run_experiment
from mrf.experiment.stopping_report import write_stopping_report
from mrf.util.retry_io import copy2 as retry_copy2
from mrf.logging.paths import experiment_dir, experiment_episodes_dir
from mrf.report.experiment import write_experiment_report
from mrf.report.repro import write_repro_manifest

_REPO_ROOT = Path(__file__).resolve().parents[3]


class LoadConfigStage:
    name = "load_config"

    def run(self, ctx: CampaignContext) -> StageResult:
        ctx.output_root.mkdir(parents=True, exist_ok=True)
        frozen = ctx.copy_frozen_config()
        ctx.mark_stage(self.name, "complete")
        ctx.log_event(self.name, "complete", path=str(frozen))
        return StageResult("complete")


class PreflightStage:
    name = "preflight"

    def run(self, ctx: CampaignContext) -> StageResult:
        if ctx.skip_validate:
            ctx.mark_stage(self.name, "skipped")
            return StageResult("skipped", "skip_validate")
        ctx.emit_progress("running preflight checks…")
        report = PreflightSuite().run(ctx)
        out = ctx.logs_dir / "preflight_report.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report.to_dict(), indent=2) + "\n", encoding="utf-8")
        for w in report.warnings:
            ctx.warnings.append(f"{w.check}:{w.message}")
        if not report.passed:
            ctx.mark_stage(self.name, "failed")
            msgs = "; ".join(e.message for e in report.errors)
            ctx.emit_progress(f"preflight FAILED — {msgs}")
            return StageResult("failed", msgs)
        warn_count = len(report.warnings)
        ctx.emit_progress(
            f"preflight OK ({report.checks_run} checks"
            + (f", {warn_count} warnings" if warn_count else "")
            + ")"
        )
        ctx.mark_stage(self.name, "complete")
        # Fixture↔live parity needs a live stack. With auto_deploy the stack comes up
        # in experiment_pipeline — writing here hangs on empty nets (nmap forever).
        if (
            ctx.config.parity.check
            and "live" in ctx.config.backends
            and not ctx.config.live.auto_deploy
        ):
            from mrf.benchmark.parity import write_parity_report

            reports_root = ctx.output_root / "reports"
            reports_root.mkdir(parents=True, exist_ok=True)
            parity_path = reports_root / "parity_report.md"
            if ctx.resume and parity_path.is_file():
                ctx.warnings.append("parity_report:skipped (resume, existing report)")
            else:
                try:
                    write_parity_report(ctx.config.scenario_id, parity_path)
                except OSError as exc:
                    ctx.warnings.append(f"parity_report:{exc}")
        elif ctx.config.parity.check and "live" in ctx.config.backends and ctx.config.live.auto_deploy:
            ctx.warnings.append("parity_report:deferred_until_after_auto_deploy")
        return StageResult("complete")


class TrainRLStage:
    name = "train_rl"

    def run(self, ctx: CampaignContext) -> StageResult:
        training = ctx.config.training
        if ctx.skip_train or training is None:
            ctx.mark_stage(self.name, "skipped")
            return StageResult("skipped")
        if ctx.force_train:
            should_train = True
        elif training.policy == "never":
            should_train = False
        elif training.policy == "always":
            should_train = True
        else:
            ckpt = training.checkpoint_out or ctx.config.checkpoint_path()
            should_train = ckpt is None or not ckpt.is_file()
        if not should_train:
            reason = "policy never" if training.policy == "never" else "checkpoint exists"
            ctx.mark_stage(self.name, "skipped", reason=reason)
            ctx.emit_progress(f"train_rl skipped ({reason})")
            return StageResult("skipped", reason)
        if training.config_path is None:
            ctx.mark_stage(self.name, "failed")
            return StageResult("failed", "training.config required when training runs")
        from mrf.rl.config import load_training_config
        from mrf.rl.unified_trainer import train_unified
        from mrf.evaluation.plots import plot_training_convergence

        ctx.emit_progress(f"training RL from {training.config_path.name}…")
        train_cfg = load_training_config(training.config_path)
        result = train_unified(train_cfg)
        ckpt = training.checkpoint_out or ctx.config.checkpoint_path()
        if ckpt and ckpt.is_file():
            plot_training_convergence(
                ckpt,
                output_path=ckpt.parent / f"{ckpt.stem}_convergence.png",
            )
            figures_dir = ctx.output_root / "figures"
            figures_dir.mkdir(parents=True, exist_ok=True)
            conv = ckpt.parent / f"{ckpt.stem}_convergence.png"
            if conv.is_file():
                shutil.copy2(conv, figures_dir / conv.name)
        ctx.mark_stage(self.name, "complete")
        ctx.emit_progress("train_rl complete")
        return StageResult("complete")


def _write_episode_human_outputs(episodes_dir: Path) -> None:
    from mrf.experiment.describe_heuristic_trace_cli import describe_heuristic_trace
    from mrf.report.decision_timeline import write_decision_timeline
    from mrf.report.episode_story import write_episode_story

    if not episodes_dir.is_dir():
        return
    for ep in sorted(p for p in episodes_dir.iterdir() if p.is_dir()):
        if (ep / "events.jsonl").is_file():
            write_decision_timeline(ep)
            write_episode_story(ep)
        manifest_path = ep / "manifest.json"
        if not manifest_path.is_file():
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        strategy = manifest.get("strategy")
        if strategy == "heuristic":
            (ep / "heuristic_reasoning.md").write_text(
                describe_heuristic_trace(ep), encoding="utf-8"
            )
        elif strategy == "human":
            reasoning = manifest.get("human_reasoning") or "(scripted oracle — no interactive reasoning)"
            (ep / "human_session.md").write_text(
                f"# Human session — {manifest.get('episode_id')}\n\n{reasoning}\n",
                encoding="utf-8",
            )


def _safe_copy2(src: Path, dest: Path) -> None:
    retry_copy2(src, dest)


def _copy_episode_artefacts(ctx: CampaignContext, experiment_id: str) -> None:
    logs_eps = experiment_episodes_dir(experiment_id)
    out_eps = ctx.episodes_dir(experiment_id)
    if not logs_eps.is_dir():
        return
    promoted_files = (
        "narrative.md",
        "episode_explanation.md",
        "episode_story.md",
        "decision_timeline.md",
        "heuristic_reasoning.md",
        "human_session.md",
        "q_learning_postmortem.md",
        "transfer_diagnostics.json",
        "events.jsonl",
        "manifest.json",
        "replay.json",
        "metrics.json",
        "steps.csv",
    )
    for ep in sorted(p for p in logs_eps.iterdir() if p.is_dir()):
        dest = out_eps / ep.name
        dest.mkdir(parents=True, exist_ok=True)
        for name in promoted_files:
            src = ep / name
            if not src.is_file():
                continue
            dst = dest / name
            if dst.is_file() and dst.stat().st_size == src.stat().st_size:
                continue
            try:
                _safe_copy2(src, dst)
            except OSError as exc:
                ctx.warnings.append(f"artefact_copy:{ep.name}/{name}:{exc}")
        # Scan XML trees are not required for metrics/synthesis and are large on live runs.


def _promote_summaries(ctx: CampaignContext, experiment_id: str) -> None:
    logs = experiment_dir(experiment_id)
    metrics_dir = ctx.metrics_dir(experiment_id)
    metrics_dir.mkdir(parents=True, exist_ok=True)
    for name in ("summary.json", "summary.csv"):
        src = logs / name
        if src.is_file():
            retry_copy2(src, metrics_dir / name)
    if ctx.layout == "structured":
        summary_src = metrics_dir / "summary.json"
        if summary_src.is_file():
            retry_copy2(summary_src, ctx.output_root / "summary.json")
    if ctx.layout == "legacy":
        for name in ("summary.json", "summary.csv"):
            src = logs / name
            if src.is_file():
                retry_copy2(src, ctx.experiment_output_dir(experiment_id) / name)
    for metric in METRIC_PATHS:
        src = logs / f"analysis_{metric}.json"
        if src.is_file():
            retry_copy2(src, metrics_dir / f"analysis_{metric}.json")


def _maybe_write_transfer_rca(ctx: CampaignContext, experiment_id: str, backend: str) -> None:
    if backend != "live":
        return
    from mrf.evaluation.diagnostics import generate_transfer_rca_markdown

    scenario_id = ctx.config.scenario_id
    offline_id = experiment_id.replace("live_replication", "matrix")
    if offline_id == experiment_id:
        offline_id = f"{scenario_id}_matrix_v1"
    offline_summary = _REPO_ROOT / "results" / offline_id / "summary.json"
    if ctx.layout == "structured":
        alt = ctx.output_root / "metrics" / "summary.json"
        if alt.is_file():
            offline_summary = alt
    live_summary = ctx.metrics_dir(experiment_id) / "summary.json"
    if not live_summary.is_file():
        live_summary = ctx.experiment_output_dir(experiment_id) / "summary.json"
    if not offline_summary.is_file() or not live_summary.is_file():
        return
    exp_logs = experiment_dir(experiment_id)
    offline_logs = experiment_dir(offline_id)
    offline_eps: dict[str, Path] = {}
    live_eps: dict[str, Path] = {}
    if offline_logs.is_dir():
        for ep in (offline_logs / "episodes").glob("*"):
            if ep.is_dir():
                strat = json.loads((ep / "manifest.json").read_text()).get("strategy")
                if strat:
                    offline_eps[strat] = ep
    if exp_logs.is_dir():
        for ep in (exp_logs / "episodes").glob("*"):
            if ep.is_dir():
                strat = json.loads((ep / "manifest.json").read_text()).get("strategy")
                if strat:
                    live_eps[strat] = ep
    md = generate_transfer_rca_markdown(
        experiment_id=experiment_id,
        offline_summary_path=offline_summary,
        live_summary_path=live_summary,
        offline_episode_dirs=offline_eps or None,
        live_episode_dirs=live_eps or None,
        checkpoint_path=ctx.config.checkpoint_path(),
    )
    out = ctx.reports_dir(experiment_id) / "transfer_rca.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")


def _maybe_evaluate_live_acceptance(ctx: CampaignContext, experiment_id: str, backend: str) -> None:
    if backend != "live" or not ctx.config.live_acceptance.enabled:
        return
    from mrf.campaign.acceptance import evaluate_live_acceptance

    scenario_id = ctx.config.scenario_id
    offline_id = experiment_id.replace("live_replication", "matrix")
    if offline_id == experiment_id:
        offline_id = f"{scenario_id}_matrix_v1"
    offline_summary = _REPO_ROOT / "results" / offline_id / "metrics" / "summary.json"
    if not offline_summary.is_file():
        offline_summary = _REPO_ROOT / "results" / offline_id / "summary.json"
    live_summary = ctx.metrics_dir(experiment_id) / "summary.json"
    if not live_summary.is_file():
        live_summary = ctx.experiment_output_dir(experiment_id) / "summary.json"
    if not offline_summary.is_file() or not live_summary.is_file():
        ctx.warnings.append("live_acceptance:missing_offline_or_live_summary")
        return

    spec = ctx.config.live_acceptance
    result = evaluate_live_acceptance(
        offline_summary,
        live_summary,
        critical_coverage_delta_max=spec.critical_coverage_delta_max,
        step_count_delta_max=spec.step_count_delta_max,
    )
    out = ctx.logs_dir / "live_acceptance_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if not result.get("passed"):
        ctx.warnings.append("live_acceptance:threshold_breach")
        for strategy, detail in result.get("strategies", {}).items():
            if not detail.get("passed"):
                ctx.warnings.append(
                    f"live_acceptance:{strategy}:crit_delta={detail.get('critical_coverage_delta')} "
                    f"step_delta={detail.get('step_count_delta')}"
                )


class ExperimentPipelineStage:
    """Run execute → metrics → narratives → analyse → export → reports → figures → transfer → repro."""

    name = "experiment_pipeline"

    def run(self, ctx: CampaignContext) -> StageResult:
        from mrf.benchmark.oracle_derive import write_oracle_brief
        from mrf.config import load_scenario_by_id
        from mrf.report.topology_diagram import write_topology_diagram

        configs = ctx.config.to_experiment_configs(
            only_strategy=ctx.only_strategy,
            seed_override=ctx.seed_override,
            repeat_override=ctx.repeat_override,
        )
        checkpoint = ctx.config.checkpoint_path()
        warnings: list[str] = []
        episode_retry = ctx.config.execution.episode_retry
        export_formats = ctx.config.outputs.export_formats

        if "live" in ctx.config.backends and ctx.config.live.auto_deploy:
            ctx.emit_progress(f"deploying live scenario {ctx.config.scenario_id}…")
            deploy_result = deploy_scenario(ctx.config.scenario_id)
            if not deploy_result.success:
                ctx.mark_stage(self.name, "failed")
                return StageResult("failed", deploy_result.message)
            ctx.emit_progress(deploy_result.message)
            if ctx.config.parity.check:
                from mrf.benchmark.parity import write_parity_report

                reports_root = ctx.output_root / "reports"
                reports_root.mkdir(parents=True, exist_ok=True)
                parity_path = reports_root / "parity_report.md"
                try:
                    ctx.emit_progress("writing fixture↔live parity report…")
                    write_parity_report(ctx.config.scenario_id, parity_path)
                except OSError as exc:
                    ctx.warnings.append(f"parity_report:{exc}")

        try:
            for cfg in configs:
                ctx.experiment_ids.append(cfg.id)
                exp_out = ctx.experiment_output_dir(cfg.id)
                exp_out.mkdir(parents=True, exist_ok=True)

                scenario = load_scenario_by_id(cfg.scenario_id)
                exp_reports = ctx.reports_dir(cfg.id)
                exp_reports.mkdir(parents=True, exist_ok=True)
                write_oracle_brief(scenario, exp_reports / "oracle_path.md")
                write_topology_diagram(scenario, exp_reports / "topology_diagram.md")
                oracle_brief = exp_reports / "oracle_brief.md"
                if not oracle_brief.exists():
                    shutil.copy2(exp_reports / "oracle_path.md", oracle_brief)

                job_count = len(list(cfg.iter_episode_jobs()))
                ctx.emit_progress(
                    f"executing {job_count} episode(s) for {cfg.id} ({cfg.backend_mode})…"
                )

                def _on_job_complete(strategy: str, seed: int | None, status: str) -> None:
                    key = f"{strategy}:{seed}"
                    ctx.job_status[key] = status
                    ctx.save_state()

                run_experiment(
                    cfg,
                    skip_completed=ctx.resume and not ctx.force,
                    only_strategy=ctx.only_strategy,
                    episode_retry=episode_retry,
                    on_job_complete=_on_job_complete,
                )
                ctx.mark_stage(f"execute_episodes:{cfg.id}", "complete")

                ctx.emit_progress(f"recomputing metrics for {cfg.id}…")
                recompute_experiment_metrics(cfg.id)
                ctx.mark_stage(f"metrics:{cfg.id}", "complete")

                write_all_episode_steps_csv(experiment_episodes_dir(cfg.id))

                if ctx.config.outputs.narratives and not ctx.skip_narratives:
                    eps_dir = experiment_episodes_dir(cfg.id)
                    write_all_episode_narratives(eps_dir)
                    write_all_episode_explanations(eps_dir)
                    _write_episode_human_outputs(eps_dir)

                if not ctx.skip_analyse:
                    grouped = load_episode_metric_values(cfg.id, metric="critical_coverage")
                    if len(grouped) >= 2:
                        ctx.emit_progress(f"analysing metrics for {cfg.id}…")
                        analyse_all_metrics(cfg.id)

                _promote_summaries(ctx, cfg.id)
                if ctx.config.outputs.promote_episodes:
                    _copy_episode_artefacts(ctx, cfg.id)

                if not ctx.skip_export:
                    ctx.emit_progress(f"exporting tables for {cfg.id}…")
                    tables_out = ctx.tables_dir(cfg.id)
                    tables_out.mkdir(parents=True, exist_ok=True)
                    export_results(
                        cfg.id,
                        output_dir=tables_out,
                        export_formats=export_formats,
                        min_n_for_inferential=ctx.config.analysis.min_n_for_inferential,
                    )
                    if ctx.layout == "structured":
                        summary_src = tables_out / "summary.json"
                        if summary_src.is_file():
                            shutil.copy2(summary_src, ctx.metrics_dir(cfg.id) / "summary.json")

                if ctx.config.outputs.reports:
                    reports_out = ctx.reports_dir(cfg.id)
                    reports_out.mkdir(parents=True, exist_ok=True)
                    write_stopping_report(
                        cfg.id,
                        output_dir=reports_out if ctx.layout == "structured" else exp_out,
                    )
                    stopping_src = (reports_out if ctx.layout == "structured" else exp_out) / "stopping_report.md"
                    if stopping_src.is_file():
                        shutil.copy2(stopping_src, reports_out / "stopping_analysis.md")
                    write_experiment_report(
                        cfg.id,
                        output_path=reports_out / "report.md"
                        if ctx.layout == "structured"
                        else exp_out / "report.md",
                    )
                    from mrf.evaluation.diagnostics import generate_strategy_diff_markdown

                    (reports_out / "strategy_diff.md").write_text(
                        generate_strategy_diff_markdown(cfg.id),
                        encoding="utf-8",
                    )
                    shutil.copy2(reports_out / "strategy_diff.md", reports_out / "strategy_comparison.md")
                    write_experiment_index(cfg.id, results_dir=exp_out)

                _maybe_write_transfer_rca(ctx, cfg.id, cfg.backend_mode)
                _maybe_evaluate_live_acceptance(ctx, cfg.id, cfg.backend_mode)

                if ctx.config.outputs.figures and not ctx.skip_figures:
                    ctx.emit_progress(f"generating figures for {cfg.id}…")
                    fig_dir = ctx.figures_dir(cfg.id)
                    fig_dir.mkdir(parents=True, exist_ok=True)
                    try:
                        from mrf.evaluation.plots import write_visual_summary

                        fig_paths = generate_figures(cfg.id, output_dir=fig_dir, checkpoint_path=checkpoint)
                        write_visual_summary(cfg.id, fig_paths, output_dir=fig_dir)
                        reports_out = ctx.reports_dir(cfg.id)
                        if reports_out.is_dir():
                            shutil.copy2(fig_dir / "visual_summary.md", reports_out / "visual_summary.md")
                    except ImportError:
                        warnings.append("figures:matplotlib_not_installed")

                if not ctx.skip_repro:
                    repro_out = ctx.repro_dir() / f"{cfg.id}_manifest.json"
                    repro_out.parent.mkdir(parents=True, exist_ok=True)
                    write_repro_manifest(
                        cfg.id,
                        output_path=repro_out,
                        experiment_config=ctx.config.source_path,
                        checkpoint=checkpoint,
                        campaign_id=ctx.campaign_id,
                    )
                    global_repro = _REPO_ROOT / "results" / "repro" / f"{cfg.id}_manifest.json"
                    global_repro.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(repro_out, global_repro)

                ctx.emit_progress(f"finished {cfg.id}")
        finally:
            if "live" in ctx.config.backends and ctx.config.live.teardown:
                ctx.emit_progress(f"tearing down live scenario {ctx.config.scenario_id}…")
                teardown_result = teardown_scenario(ctx.config.scenario_id)
                ctx.emit_progress(teardown_result.message)

        ctx.warnings.extend(warnings)
        _write_campaign_summary(ctx)
        from mrf.report.run_brief import write_campaign_summary_md, write_research_brief
        from mrf.report.campaign_notes import write_campaign_lab_notes
        from mrf.report.instrument_validation import (
            write_instrument_validation,
            write_metrics_calibration_csv,
        )
        from mrf.evaluation.figures import build_figure_pack

        write_research_brief(ctx.output_root)
        write_campaign_summary_md(ctx.output_root)
        write_campaign_lab_notes(ctx.campaign_id, output_dir=ctx.output_root)
        from mrf.analysis.failure import analyse_campaign_failures, write_failure_analysis_markdown

        failure_report = analyse_campaign_failures(ctx.output_root, campaign_id=ctx.campaign_id)
        write_failure_analysis_markdown(
            failure_report,
            ctx.output_root / "reports" / "failure_analysis.md",
        )
        from mrf.report.hypothesis_results import write_hypothesis_verdicts

        write_hypothesis_verdicts(ctx.output_root)
        if ctx.config.holdout_scenarios:
            from mrf.report.holdout_analysis import write_holdout_analysis

            write_holdout_analysis(
                ctx.output_root,
                campaign_id=ctx.config.id,
                train_scenario=ctx.config.scenario_id,
                holdout_scenarios=ctx.config.holdout_scenarios,
            )
        if "live" in ctx.config.backends:
            from mrf.report.sim_to_real_report import write_sim_to_real_report

            write_sim_to_real_report(ctx.output_root)

        reports_root = ctx.output_root / "reports"
        reports_root.mkdir(parents=True, exist_ok=True)
        for eid in ctx.experiment_ids:
            exp_reports = reports_root / eid
            exp_reports.mkdir(parents=True, exist_ok=True)
            write_instrument_validation(eid, exp_reports)
            from mrf.report.behaviour_comparison import write_behaviour_comparison

            write_behaviour_comparison(eid, exp_reports / "behaviour_comparison.md")
            if len(ctx.experiment_ids) == 1:
                shutil.copy2(
                    exp_reports / "instrument_validation.md",
                    reports_root / "instrument_validation.md",
                )
                shutil.copy2(
                    exp_reports / "behaviour_comparison.md",
                    reports_root / "behaviour_comparison.md",
                )
            tables_dir = ctx.tables_dir(eid)
            tables_dir.mkdir(parents=True, exist_ok=True)
            write_metrics_calibration_csv(eid, tables_dir)
            if ctx.config.outputs.figures and not ctx.skip_figures:
                try:
                    build_figure_pack(
                        eid,
                        campaign_id=ctx.campaign_id,
                        scenario_id=_experiment_scenario_id(eid, ctx),
                        output_dir=ctx.output_root / "chapter_figures",
                        checkpoint_path=checkpoint,
                        min_n_for_inferential=ctx.config.analysis.min_n_for_inferential,
                    )
                except ImportError:
                    warnings.append("figure_pack:matplotlib_not_installed")

        ctx.mark_stage(self.name, "complete")
        ctx.emit_progress("experiment pipeline complete")
        return StageResult("complete", warnings=warnings)


def _experiment_scenario_id(experiment_id: str, ctx: CampaignContext) -> str:
    exp_path = experiment_dir(experiment_id) / "experiment.json"
    if exp_path.is_file():
        doc = json.loads(exp_path.read_text(encoding="utf-8"))
        scenario = doc.get("scenario_id")
        if scenario:
            return str(scenario)
    prefix = f"{ctx.config.id}__"
    if experiment_id.startswith(prefix):
        return experiment_id[len(prefix) :]
    return ctx.config.scenario_id


def _write_campaign_summary(ctx: CampaignContext) -> None:
    if not ctx.experiment_ids:
        return
    train_id = ctx.config.id
    summaries: dict[str, Any] = {}
    for eid in ctx.experiment_ids:
        src = ctx.metrics_dir(eid) / "summary.json"
        if not src.is_file():
            src = ctx.experiment_output_dir(eid) / "summary.json"
        if src.is_file():
            summaries[eid] = json.loads(src.read_text(encoding="utf-8"))
    if not summaries:
        return
    dest = ctx.output_root / "campaign_summary.json"
    if len(summaries) == 1:
        dest.write_text(json.dumps(next(iter(summaries.values())), indent=2) + "\n", encoding="utf-8")
        return
    payload = {
        "campaign_id": ctx.config.id,
        "train_scenario": ctx.config.scenario_id,
        "train_experiment_id": train_id,
        "holdout_scenarios": list(ctx.config.holdout_scenarios),
        "slices": summaries,
    }
    if train_id in summaries:
        payload.update(summaries[train_id])
    dest.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


class ContractStage:
    name = "validate_contract"

    def run(self, ctx: CampaignContext, artifacts) -> StageResult:
        from mrf.campaign.fairness import validate_learner_fairness, write_fairness_report
        from mrf.campaign.index import write_campaign_index

        fairness = validate_learner_fairness(ctx.config)
        write_fairness_report(fairness, ctx.output_root / "fairness_report.json")
        if not fairness.passed and not ctx.partial_ok:
            ctx.mark_stage(self.name, "failed")
            msgs = "; ".join(f"{v.code}: {v.message}" for v in fairness.violations)
            return StageResult("failed", msgs)

        episode_count = sum(
            len(list(experiment_episodes_dir(eid).iterdir()))
            for eid in ctx.experiment_ids
            if experiment_episodes_dir(eid).is_dir()
        )
        artifacts.register_expected(ctx.config, episode_count)
        for exp_id in ctx.experiment_ids:
            artifacts.register_episode_artefacts(exp_id)
        result = artifacts.validate()
        artifacts.write_contract_report(result)
        write_campaign_index(ctx)
        manifest_path = artifacts.write_campaign_manifest(ctx.config)
        if not manifest_path.is_file():
            result.violations.append(f"missing required: {manifest_path}")
            result.passed = False
        if not result.passed and not ctx.partial_ok:
            ctx.mark_stage(self.name, "failed")
            return StageResult("failed", "; ".join(result.violations))
        ctx.mark_stage(self.name, "complete")
        return StageResult("complete" if result.passed else "partial", warnings=result.warnings)


class ReadmeStage:
    name = "write_readme"

    def run(self, ctx: CampaignContext) -> StageResult:
        state = ctx.load_state() or {}
        status = state.get("status", "completed")
        write_campaign_index(ctx)
        from mrf.campaign.publish import copy_publication_readme

        copy_publication_readme(ctx.output_root)
        limitations: list[str] = []
        inferential_ns = [
            len(s.seeds)
            for s in ctx.config.strategies
            if s.strategy != "human" and s.seeds
        ]
        min_n = min(inferential_ns) if inferential_ns else 0
        required_n = ctx.config.analysis.min_n_for_inferential
        if ctx.config.phase == "confirmatory":
            if min_n < required_n:
                limitations.append(
                    f"Confirmatory min n={min_n} per inferential strategy "
                    f"(required ≥{required_n}): treat as partial — do not over-claim."
                )
            else:
                limitations.append(
                    f"Confirmatory min n={min_n} per inferential strategy "
                    f"(required ≥{required_n}). `human` remains n=1 descriptive."
                )
        if ctx.config.protocol_path:
            proto = Path(ctx.config.protocol_path)
            try:
                proto_disp = proto.resolve().relative_to(_REPO_ROOT).as_posix()
            except ValueError:
                proto_disp = proto.as_posix()
            limitations.append(f"Protocol: `{proto_disp}`")
        lines = [
            f"# Campaign {ctx.campaign_id}",
            "",
            f"Generated by `mrf-run campaign`.",
            "",
            f"- Scenario: `{ctx.config.scenario_id}`",
            f"- Phase: `{ctx.config.phase}`",
            f"- Backends: {', '.join(ctx.config.backends)}",
            f"- Experiments: {', '.join(ctx.experiment_ids)}",
            f"- Min inferential seeds: `{min_n}`",
            "",
            "Promoted raw logs: `episodes/*/events.jsonl`, `manifest.json`, `replay.json`, `scans/`.",
            "",
            "## Navigation",
            "",
            "- [INDEX.md](INDEX.md) — artefact index",
            "- [manifest.json](manifest.json) — reproducibility checksums",
            "- [tables/](tables/) — descriptive and inferential tables",
            "- [figures/](figures/) — plots",
            "- [reports/](reports/) — narrative reports (incl. `oracle_brief.md`, `strategy_diff.md`)",
            "- [episodes/](episodes/) — per-episode logs and narratives",
            "",
        ]
        if limitations:
            lines.extend(["## Known limitations", ""])
            for item in limitations:
                lines.append(f"- {item}")
            lines.append("")
        if status == "partial":
            lines.insert(4, "> **Partial run** — re-run with `--resume` to complete.",)
        shipped_warnings = [w for w in ctx.warnings if not str(w).startswith("GitDirtyTree")]
        if shipped_warnings:
            lines.extend(["## Warnings", ""])
            for w in shipped_warnings:
                lines.append(f"- {w}")
            lines.append("")
        path = ctx.output_root / "README.md"
        path.write_text("\n".join(lines), encoding="utf-8")
        ctx.mark_stage(self.name, "complete")
        ctx.save_state("completed")
        return StageResult("complete")
