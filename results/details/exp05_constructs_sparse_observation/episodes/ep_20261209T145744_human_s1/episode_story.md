# Episode story — ep_20261209T145744_human_s1

**Strategy:** oracle (scripted validator path) | **Scenario:** sparse_observation_v1 | **Seed:** 1

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.25** | Steps: **2**
- Regret vs oracle: **0** steps
- Oracle alignment: **1.0**
- Exploitation success: **False** | Facts/action: **1.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 2 | `pivot(jump01)` | 0 | 0.0 | 0.0 | — |
| 3 | `service_scan(internal)` | 0 | 0.0 | 0.0 | — |
| 4 | `stop` | 0 | 0.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **2**
First pivot at step: **2**

## Stopping rationale

voluntary stop

## Action justification

Scripted validator-optimal path — see campaign `reports/oracle_path.md`.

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
