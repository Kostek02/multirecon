# Episode story — ep_20261209T151425_dqn_s35

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 35

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **19**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.5263**
- Exploitation success: **True** | Facts/action: **3.4211**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 8 | 0.0 | 57.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 5 | `service_scan(vpn)` | 2 | 0.0 | 12.0 | — |
| 6 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 7 | `service_scan(user)` | 12 | 0.0 | 87.0 | — |
| 8 | `host_discovery(server)` | 6 | 0.25 | 59.0 | — |
| 9 | `service_scan(server)` | 9 | 0.25 | 52.0 | — |
| 10 | `pivot(host24)` | 1 | 0.25 | 33.0 | — |
| 11 | `service_scan(db)` | 0 | 0.25 | -5.0 | redundant, plateau |
| 12 | `service_scan(db)` | 7 | 0.5 | 57.0 | — |
| 13 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 14 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 17 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 18 | `subnet_discovery(mgmt)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 19 | `host_discovery(mgmt)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **65**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3684**
Information plateau at steps: [11, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
