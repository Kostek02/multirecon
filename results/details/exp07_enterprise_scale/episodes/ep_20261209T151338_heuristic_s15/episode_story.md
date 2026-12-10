# Episode story — ep_20261209T151338_heuristic_s15

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 15

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.25** | Service: **1.0** | Steps: **32**
- Regret vs oracle: **22** steps
- Oracle alignment: **0.3125**
- Exploitation success: **True** | Facts/action: **0.9375**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 7 | 0.0 | 42.0 | R3 |
| 4 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 5 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 6 | `host_discovery(mgmt)` | 3 | 0.0 | 29.0 | R4 |
| 7 | `service_scan(mgmt)` | 6 | 0.25 | 37.0 | R3 |
| 8 | `service_scan(mgmt)` | 1 | 0.25 | 2.0 | R3 |
| 9 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 10 | `service_scan(vpn)` | 3 | 0.25 | 12.0 | R3 |
| 11 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 12 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 13 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 14 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 15 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 16 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 17 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 18 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 19 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 20 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 21 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 22 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 23 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 24 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 25 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 26 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 27 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 28 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 29 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 30 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 31 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |
| 32 | `host_discovery(dmz)` | 0 | 0.25 | -3.0 | redundant, plateau, R7 |

## Knowledge growth

Total new facts discovered: **30**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **22** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.7188**
Information plateau at steps: [4, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
