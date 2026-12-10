# Episode story — ep_20261209T151350_heuristic_s96

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 96

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.5** | Service: **1.0** | Steps: **29**
- Regret vs oracle: **19** steps
- Oracle alignment: **0.3448**
- Exploitation success: **True** | Facts/action: **2.1724**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 7 | 0.0 | 37.0 | R3 |
| 4 | `host_discovery(mgmt)` | 3 | 0.25 | 29.0 | R4 |
| 5 | `service_scan(mgmt)` | 7 | 0.25 | 42.0 | R3 |
| 6 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 8 | `service_scan(vpn)` | 5 | 0.25 | 27.0 | R3 |
| 9 | `host_discovery(server)` | 6 | 0.5 | 59.0 | R4 |
| 10 | `service_scan(server)` | 7 | 0.5 | 37.0 | R3 |
| 11 | `service_scan(server)` | 1 | 0.5 | 2.0 | R3 |
| 12 | `host_discovery(user)` | 8 | 0.5 | 79.0 | R4 |
| 13 | `service_scan(user)` | 7 | 0.5 | 32.0 | R3 |
| 14 | `service_scan(user)` | 0 | 0.5 | -5.0 | redundant, plateau, R3 |
| 15 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 20 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 21 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 22 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 23 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 24 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 25 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 26 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 27 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 28 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |
| 29 | `host_discovery(user)` | 0 | 0.5 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **63**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **19** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5517**
Information plateau at steps: [14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
