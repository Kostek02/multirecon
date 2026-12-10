# Episode story — ep_20261209T151347_heuristic_s78

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 78

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **30**
- Regret vs oracle: **20** steps
- Oracle alignment: **0.3333**
- Exploitation success: **True** | Facts/action: **2.0667**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `service_scan(dmz)` | 7 | 0.0 | 37.0 | R3 |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 4 | `host_discovery(mgmt)` | 4 | 0.25 | 39.0 | R4 |
| 5 | `service_scan(mgmt)` | 6 | 0.25 | 32.0 | R3 |
| 6 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 8 | `service_scan(vpn)` | 1 | 0.25 | 2.0 | R3 |
| 9 | `service_scan(vpn)` | 4 | 0.25 | 22.0 | R3 |
| 10 | `host_discovery(server)` | 0 | 0.25 | -3.0 | redundant, plateau, R4 |
| 11 | `host_discovery(server)` | 7 | 0.5 | 69.0 | R4 |
| 12 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 13 | `service_scan(server)` | 7 | 0.5 | 37.0 | R3 |
| 14 | `service_scan(server)` | 2 | 0.5 | 7.0 | R3 |
| 15 | `host_discovery(db)` | 2 | 0.75 | 19.0 | R4 |
| 16 | `host_discovery(user)` | 7 | 0.75 | 69.0 | R4 |
| 17 | `host_discovery(db)` | 1 | 0.75 | 9.0 | R6 |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(db)` | 1 | 0.75 | 9.0 | R6 |
| 20 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 21 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 27 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 28 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 29 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 30 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **62**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **20** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4333**
Information plateau at steps: [10, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
