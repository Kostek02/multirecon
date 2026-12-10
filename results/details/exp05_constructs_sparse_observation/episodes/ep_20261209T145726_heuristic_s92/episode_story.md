# Episode story — ep_20261209T145726_heuristic_s92

**Strategy:** heuristic | **Scenario:** sparse_observation_v1 | **Seed:** 92

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **13**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.3077**
- Exploitation success: **False** | Facts/action: **0.5385**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 2 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | R4 |
| 5 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | R3 |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 7 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 8 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 12 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 13 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **8**
First pivot at step: **6**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 5

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6923**
Information plateau at steps: [1, 2, 3, 7, 9, 10, 11, 12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
