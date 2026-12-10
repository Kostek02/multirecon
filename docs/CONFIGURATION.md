# Configuration — MultiRecon

Operator guide for this repository. Cite evaluation numbers only from `results/report/` and `results/details/`.

This is a **recon-strategy MDP benchmark**: strategies share one kernel, logging path, and metrics. It is not a detection, stealth, or defender evaluation.

## What this package is

| Layer | Path |
| --- | --- |
| Code | `mrf/`, `envs/`, `strategy/`, `scenarios/` |
| Freeze configs | `experiments/dissertation/`, `experiments/protocols/confirmatory_v3_0_0.yaml` |
| Frozen policies (eval) | `tests/fixtures/checkpoints/` |
| Research run | `results/details/<campaign>/` (incl. episodes, `seed_metrics.csv`, `tables/`, `repro/`) |
| Claim pack | `results/report/` (`STATS.md`, `NUMBERS.md`, `H_VERDICTS.md`, curated figures) |

**Cost model:** action-count (and derived step metrics). There is **no** detection, dwell-time, or fingerprinting model.

**Oracle:** machine id `human` — scripted expert path, n=1, excluded from KW/MWU pairwise tests. Display label: oracle.

## Requirements

- Python **3.10+**, pip, venv
- Optional: Docker + Nmap on `PATH` — **live H8 only**
- Optional: PyTorch — DQN train/eval (`pip install -e ".[torch]"`)

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .\.venv\Scripts\Activate.ps1
pip install -e ".[dev,plots,rl]"
# DQN:
pip install -e ".[torch]"
./mrf.sh verify-full        # Windows: .\mrf.ps1 verify-full
```

Entry point: `multirecon` / `mrf-*` console scripts from `setup.py`. Prefer `./mrf.sh` / `.\mrf.ps1`.

## Frozen checkpoints vs retraining (do not conflate)

1. **Confirmatory evaluation (freeze)** uses **frozen** checkpoints under `tests/fixtures/checkpoints/` referenced by campaign YAMLs. Do **not** retrain to reproduce the published tables.
2. **Optional offline training** (`mrf-train` + `experiments/training/*.yaml`) produces new weights. Those replace freeze numbers **only** if you intentionally re-freeze, re-run campaigns, and rebuild `results/report/`.
3. Until you re-freeze, treat `results/details/` + `results/report/` as the locked research run.

## Run a freeze campaign (offline)

```bash
mrf-run campaign experiments/dissertation/EXP01_Reconnaissance_Foundations/campaign.yaml
```

Offline fixture backend is the default. Index: `experiments/dissertation/CONFIRMATORY_FREEZE.md`.  
Offline learner **n = 100**; live Docker H8 **n = 30**; `training.policy: never` on eval campaigns.

## Live Docker (H8 only)

Same topology as the offline scenario; real Nmap against docker-compose. This checks **offline→live metric parity on that lab topology**. It does **not** measure detectability, pivoting in the wild, or operational stealth.

Needs Docker engine + Nmap. Example:

```bash
mrf-run campaign experiments/dissertation/EXP08_Sim_To_Real/tiny_office.yaml
```

Incomplete live instructions beyond compose/Nmap availability are out of scope for this guide — see scenario `compose` under `scenarios/<id>/`.

## Reproducibility artefacts

Per campaign under `results/details/<id>/`:

- `seed_metrics.csv`, `summary.json` / `campaign_summary.json`
- `tables/tables_inferential.md` — KW / MWU / BH / Cliff’s δ
- `repro/` — capture manifests
- `episodes/` — run logs for the confirmatory set
- `research_brief.md`

Pack index: `results/report/NUMBERS.md`. Citeable stats sheet: `results/report/STATS.md`.

## Rebuild claim pack / figures

```bash
python -m mrf.report.fact_pack
python -m mrf.report.thesis_figures
```

## Related docs

- [`architecture.md`](architecture.md) — package layout  
- [`strategies.md`](strategies.md) — strategy IV  
- [`../results/report/NAMING.md`](../results/report/NAMING.md) — display names (Compact/Structured; offline sim vs live Docker)
