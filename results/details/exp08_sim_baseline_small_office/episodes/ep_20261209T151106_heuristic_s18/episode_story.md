# Episode story — ep_20261209T151106_heuristic_s18

**Strategy:** heuristic | **Scenario:** small_office | **Seed:** 18

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **35**
- Regret vs oracle: **29** steps
- Oracle alignment: **0.1714**
- Exploitation success: **False** | Facts/action: **0.3714**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 4 | 0.0 | 17.0 | R3 |
| 4 | `host_discovery(user_lan)` | 1 | 0.0 | 9.0 | R4 |
| 5 | `service_scan(user_lan)` | 3 | 0.0 | 17.0 | R3 |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 7 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 8 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 11 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 12 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 13 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 14 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 15 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 16 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 17 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 18 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 19 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 20 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 21 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 22 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 23 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 24 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 25 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 26 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 27 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 28 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 29 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 30 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 31 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 32 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 33 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 34 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 35 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |

## Knowledge growth

Total new facts discovered: **13**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **29** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.8571**
Information plateau at steps: [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
