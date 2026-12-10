# Episode story — ep_20261209T151344_heuristic_s59

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 59

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.5** | Service: **1.0** | Steps: **28**
- Regret vs oracle: **18** steps
- Oracle alignment: **0.3571**
- Exploitation success: **True** | Facts/action: **2.1786**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `service_scan(dmz)` | 8 | 0.0 | 47.0 | R3 |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 4 | `host_discovery(mgmt)` | 4 | 0.0 | 39.0 | R4 |
| 5 | `service_scan(mgmt)` | 4 | 0.0 | 17.0 | R3 |
| 6 | `host_discovery(vpn)` | 4 | 0.0 | 39.0 | R4 |
| 7 | `pivot(host07)` | 2 | 0.0 | 68.0 | R2 |
| 8 | `service_scan(vpn)` | 3 | 0.0 | 12.0 | R3 |
| 9 | `service_scan(vpn)` | 1 | 0.0 | 2.0 | R3 |
| 10 | `host_discovery(server)` | 8 | 0.25 | 79.0 | R4 |
| 11 | `pivot(host24)` | 1 | 0.25 | 33.0 | R2 |
| 12 | `service_scan(server)` | 7 | 0.25 | 32.0 | R3 |
| 13 | `service_scan(server)` | 1 | 0.25 | 2.0 | R3 |
| 14 | `host_discovery(db)` | 4 | 0.5 | 39.0 | R4 |
| 15 | `service_scan(db)` | 2 | 0.5 | 7.0 | R3 |
| 16 | `host_discovery(user)` | 6 | 0.5 | 59.0 | R4 |
| 17 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 20 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 21 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 27 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 28 | `host_discovery(db)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **61**
First pivot at step: **3**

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
