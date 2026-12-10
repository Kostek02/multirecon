# Episode story — ep_20261209T151424_dqn_s34

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 34

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **22**
- Regret vs oracle: **12** steps
- Oracle alignment: **0.4545**
- Exploitation success: **True** | Facts/action: **3.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `host_discovery(vpn)` | 4 | 0.25 | 39.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 7 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 8 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 9 | `service_scan(server)` | 6 | 0.5 | 27.0 | — |
| 10 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 11 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 12 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 13 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 14 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 15 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 16 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 17 | `service_scan(db)` | 9 | 0.75 | 72.0 | — |
| 18 | `service_scan(vpn)` | 3 | 0.75 | 12.0 | — |
| 19 | `service_scan(vpn)` | 1 | 0.75 | 2.0 | — |
| 20 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 21 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 22 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **66**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **12** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4545**
Information plateau at steps: [10, 11, 12, 13, 14, 15, 16, 20, 21, 22]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
