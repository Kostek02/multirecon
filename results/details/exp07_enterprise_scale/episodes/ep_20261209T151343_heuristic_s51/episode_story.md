# Episode story — ep_20261209T151343_heuristic_s51

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 51

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **26**
- Regret vs oracle: **16** steps
- Oracle alignment: **0.3846**
- Exploitation success: **True** | Facts/action: **1.9231**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 5 | 0.0 | 22.0 | R3 |
| 4 | `host_discovery(mgmt)` | 4 | 0.0 | 39.0 | R4 |
| 5 | `service_scan(mgmt)` | 5 | 0.25 | 27.0 | R3 |
| 6 | `service_scan(mgmt)` | 0 | 0.25 | -5.0 | redundant, plateau, R3 |
| 7 | `service_scan(mgmt)` | 0 | 0.25 | -5.0 | redundant, plateau, R3 |
| 8 | `service_scan(mgmt)` | 1 | 0.25 | 2.0 | R3 |
| 9 | `host_discovery(vpn)` | 4 | 0.25 | 39.0 | R4 |
| 10 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 11 | `service_scan(vpn)` | 2 | 0.25 | 7.0 | R3 |
| 12 | `service_scan(vpn)` | 1 | 0.25 | 2.0 | R3 |
| 13 | `service_scan(vpn)` | 1 | 0.25 | 2.0 | R3 |
| 14 | `host_discovery(server)` | 6 | 0.5 | 59.0 | R4 |
| 15 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 16 | `host_discovery(db)` | 4 | 0.75 | 39.0 | R4 |
| 17 | `host_discovery(user)` | 7 | 0.75 | 69.0 | R4 |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 20 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 21 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **50**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **16** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4231**
Information plateau at steps: [6, 7, 18, 19, 20, 21, 22, 23, 24, 25, 26]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
