# Episode story — ep_20261209T151339_heuristic_s24

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 24

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **26**
- Regret vs oracle: **16** steps
- Oracle alignment: **0.3846**
- Exploitation success: **True** | Facts/action: **2.0769**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 5 | 0.0 | 27.0 | R3 |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 5 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 6 | `host_discovery(mgmt)` | 4 | 0.0 | 39.0 | R4 |
| 7 | `service_scan(mgmt)` | 3 | 0.0 | 12.0 | R3 |
| 8 | `service_scan(mgmt)` | 2 | 0.25 | 12.0 | R3 |
| 9 | `service_scan(mgmt)` | 1 | 0.25 | 2.0 | R3 |
| 10 | `host_discovery(vpn)` | 4 | 0.25 | 39.0 | R4 |
| 11 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 12 | `service_scan(vpn)` | 3 | 0.25 | 12.0 | R3 |
| 13 | `service_scan(vpn)` | 1 | 0.25 | 2.0 | R3 |
| 14 | `host_discovery(server)` | 7 | 0.5 | 69.0 | R4 |
| 15 | `host_discovery(user)` | 7 | 0.5 | 69.0 | R4 |
| 16 | `host_discovery(server)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(server)` | 1 | 0.5 | 9.0 | R6 |
| 18 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 19 | `host_discovery(db)` | 3 | 0.5 | 29.0 | R4 |
| 20 | `host_discovery(db)` | 1 | 0.75 | 9.0 | R6 |
| 21 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **54**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **16** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2692**
Information plateau at steps: [16, 21, 22, 23, 24, 25, 26]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
