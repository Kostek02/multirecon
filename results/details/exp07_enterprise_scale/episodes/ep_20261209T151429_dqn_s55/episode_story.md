# Episode story — ep_20261209T151429_dqn_s55

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 55

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **21**
- Regret vs oracle: **11** steps
- Oracle alignment: **0.4762**
- Exploitation success: **True** | Facts/action: **3.3333**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 4 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 5 | `host_discovery(vpn)` | 1 | 0.25 | 9.0 | — |
| 6 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 7 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 8 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 11 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 12 | `service_scan(server)` | 7 | 0.5 | 32.0 | — |
| 13 | `host_discovery(db)` | 4 | 0.75 | 39.0 | — |
| 14 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(vpn)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(vpn)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 17 | `subnet_discovery(vpn)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 18 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 19 | `service_scan(vpn)` | 1 | 0.75 | 2.0 | — |
| 20 | `service_scan(db)` | 4 | 0.75 | 27.0 | — |
| 21 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **70**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **11** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.381**
Information plateau at steps: [10, 11, 14, 15, 16, 17, 18, 21]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
