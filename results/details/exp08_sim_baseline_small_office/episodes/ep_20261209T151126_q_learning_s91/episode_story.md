# Episode story — ep_20261209T151126_q_learning_s91

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 91

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **30**
- Regret vs oracle: **24** steps
- Oracle alignment: **0.2**
- Exploitation success: **False** | Facts/action: **0.5333**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(user_lan)` | 4 | 0.0 | 27.0 | — |
| 5 | `service_scan(user_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 6 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(user_lan)` | 1 | 0.0 | 9.0 | — |
| 8 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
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
| 28 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | — |
| 29 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 30 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **16**
First critical asset at step: **28**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 2

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **24** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.7667**
Information plateau at steps: [5, 6, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29, 30]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
