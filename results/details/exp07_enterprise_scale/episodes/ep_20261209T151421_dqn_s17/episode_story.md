# Episode story — ep_20261209T151421_dqn_s17

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 17

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **23**
- Regret vs oracle: **13** steps
- Oracle alignment: **0.4348**
- Exploitation success: **True** | Facts/action: **2.7391**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 4 | `service_scan(vpn)` | 4 | 0.0 | 27.0 | — |
| 5 | `service_scan(mgmt)` | 6 | 0.25 | 42.0 | — |
| 6 | `service_scan(vpn)` | 2 | 0.25 | 12.0 | — |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 8 | `service_scan(user)` | 12 | 0.25 | 87.0 | — |
| 9 | `host_discovery(server)` | 6 | 0.5 | 59.0 | — |
| 10 | `service_scan(server)` | 8 | 0.5 | 47.0 | — |
| 11 | `host_discovery(mgmt)` | 2 | 0.5 | 19.0 | — |
| 12 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 13 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 14 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 15 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 16 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 17 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 18 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 19 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 20 | `subnet_discovery(db)` | 4 | 0.75 | 38.0 | — |
| 21 | `service_scan(vpn)` | 2 | 0.75 | 12.0 | — |
| 22 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 23 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **63**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **13** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3913**
Information plateau at steps: [12, 13, 15, 16, 17, 18, 19, 22, 23]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
