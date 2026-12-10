# Episode story — ep_20261209T151431_dqn_s71

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 71

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **25**
- Regret vs oracle: **15** steps
- Oracle alignment: **0.4**
- Exploitation success: **True** | Facts/action: **2.56**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `service_scan(vpn)` | 8 | 0.25 | 57.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 10 | 0.25 | 72.0 | — |
| 7 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 8 | `service_scan(server)` | 8 | 0.5 | 37.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 11 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 12 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 13 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 14 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 15 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 16 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 17 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 18 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 19 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 20 | `service_scan(db)` | 7 | 0.75 | 57.0 | — |
| 21 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 22 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 23 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 24 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 25 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **64**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **15** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6**
Information plateau at steps: [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
