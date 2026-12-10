# Episode story — ep_20261209T144412_q_learning_s35

**Strategy:** q_learning | **Scenario:** tiny_office | **Seed:** 35

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **21**
- Regret vs oracle: **17** steps
- Oracle alignment: **0.1905**
- Exploitation success: **True** | Facts/action: **0.3333**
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
| 18 | `host_discovery(dmz)` | 0 | 0.0 | 14.0 | redundant, plateau |
| 19 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 20 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 21 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **20**
First pivot at step: **19**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **17** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.8095**
Information plateau at steps: [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
