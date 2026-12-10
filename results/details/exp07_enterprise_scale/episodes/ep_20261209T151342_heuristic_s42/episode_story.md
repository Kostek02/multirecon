# Episode story — ep_20261209T151342_heuristic_s42

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 42

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **28**
- Regret vs oracle: **18** steps
- Oracle alignment: **0.3571**
- Exploitation success: **True** | Facts/action: **2.25**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 7 | 0.0 | 37.0 | R3 |
| 4 | `host_discovery(mgmt)` | 5 | 0.25 | 49.0 | R4 |
| 5 | `service_scan(mgmt)` | 4 | 0.25 | 17.0 | R3 |
| 6 | `service_scan(mgmt)` | 1 | 0.25 | 2.0 | R3 |
| 7 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 8 | `service_scan(vpn)` | 5 | 0.25 | 27.0 | R3 |
| 9 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 10 | `host_discovery(server)` | 7 | 0.5 | 69.0 | R4 |
| 11 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 12 | `service_scan(server)` | 8 | 0.5 | 42.0 | R3 |
| 13 | `service_scan(server)` | 1 | 0.5 | 2.0 | R3 |
| 14 | `host_discovery(db)` | 3 | 0.75 | 29.0 | R4 |
| 15 | `service_scan(db)` | 4 | 0.75 | 22.0 | R3 |
| 16 | `host_discovery(user)` | 5 | 0.75 | 49.0 | R4 |
| 17 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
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

Total new facts discovered: **63**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **18** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4286**
Information plateau at steps: [17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
