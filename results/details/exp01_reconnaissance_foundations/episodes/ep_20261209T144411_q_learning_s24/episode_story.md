# Episode story — ep_20261209T144411_q_learning_s24

**Strategy:** q_learning | **Scenario:** tiny_office | **Seed:** 24

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **35**
- Regret vs oracle: **31** steps
- Oracle alignment: **0.1143**
- Exploitation success: **True** | Facts/action: **0.2**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 22 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 23 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 24 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 25 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 26 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 27 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 28 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 29 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 30 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 31 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 32 | `host_discovery(dmz)` | 0 | 0.0 | 14.0 | redundant, plateau |
| 33 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 34 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 35 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **34**
First pivot at step: **33**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **31** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.8857**
Information plateau at steps: [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
