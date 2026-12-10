# Episode story — ep_20261209T150159_no_recon_s55

**Strategy:** no_recon | **Scenario:** information_dependency_v2 | **Seed:** 55

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.0** | Steps: **1**
- Regret vs oracle: **0** steps
- Oracle alignment: **1.0**
- Exploitation success: **False** | Facts/action: **0.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `stop` | 0 | 0.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **0**

## Stopping rationale

Policy always selects stop on first decision.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **0** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
