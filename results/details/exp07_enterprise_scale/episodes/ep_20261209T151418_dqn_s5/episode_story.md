# Episode story — ep_20261209T151418_dqn_s5

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 5

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.5** | Service: **1.0** | Steps: **22**
- Regret vs oracle: **12** steps
- Oracle alignment: **0.4545**
- Exploitation success: **True** | Facts/action: **2.9091**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.25 | 42.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 7 | `host_discovery(server)` | 5 | 0.25 | 49.0 | — |
| 8 | `service_scan(server)` | 11 | 0.5 | 67.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `host_discovery(mgmt)` | 1 | 0.5 | 9.0 | — |
| 11 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 12 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 13 | `service_scan(db)` | 6 | 0.5 | 42.0 | — |
| 14 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 17 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 18 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 19 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 20 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 21 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 22 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **64**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **12** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5**
Information plateau at steps: [11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
