# Episode story — ep_20261209T151112_heuristic_s94

**Strategy:** heuristic | **Scenario:** small_office | **Seed:** 94

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **13**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.4615**
- Exploitation success: **True** | Facts/action: **1.3846**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 3 | 0.0 | 12.0 | R3 |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 5 | `host_discovery(user_lan)` | 3 | 0.0 | 29.0 | R4 |
| 6 | `pivot(files01)` | 1 | 0.0 | 33.0 | R2 |
| 7 | `service_scan(user_lan)` | 2 | 0.0 | 7.0 | R3 |
| 8 | `service_scan(user_lan)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 9 | `service_scan(user_lan)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 10 | `service_scan(user_lan)` | 1 | 0.0 | 2.0 | R3 |
| 11 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | R4 |
| 12 | `service_scan(server_lan)` | 1 | 1.0 | 2.0 | R3 |
| 13 | `stop` | 0 | 1.0 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **11**
First pivot at step: **2**

## Stopping rationale

R1 catalogue complete | Steps after critical: 2

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1538**
Information plateau at steps: [8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
