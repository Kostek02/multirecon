# Episode story — ep_20261209T151336_heuristic_s8

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 8

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **28**
- Regret vs oracle: **18** steps
- Oracle alignment: **0.3571**
- Exploitation success: **True** | Facts/action: **2.2143**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 8 | 0.0 | 47.0 | R3 |
| 4 | `host_discovery(mgmt)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 5 | `host_discovery(mgmt)` | 4 | 0.25 | 39.0 | R4 |
| 6 | `service_scan(mgmt)` | 6 | 0.25 | 32.0 | R3 |
| 7 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 8 | `service_scan(vpn)` | 4 | 0.25 | 22.0 | R3 |
| 9 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 10 | `service_scan(vpn)` | 0 | 0.25 | -5.0 | redundant, plateau, R3 |
| 11 | `service_scan(vpn)` | 0 | 0.25 | -5.0 | redundant, plateau, R3 |
| 12 | `service_scan(vpn)` | 1 | 0.25 | 2.0 | R3 |
| 13 | `host_discovery(server)` | 8 | 0.5 | 79.0 | R4 |
| 14 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 15 | `service_scan(server)` | 7 | 0.5 | 32.0 | R3 |
| 16 | `host_discovery(db)` | 4 | 0.75 | 39.0 | R4 |
| 17 | `host_discovery(user)` | 8 | 0.75 | 79.0 | R4 |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 20 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 21 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 27 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 28 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **62**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **18** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5**
Information plateau at steps: [4, 10, 11, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
