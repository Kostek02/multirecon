# Episode story — ep_20261209T151431_dqn_s67

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 67

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.5** | Service: **1.0** | Steps: **19**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.5263**
- Exploitation success: **True** | Facts/action: **3.3684**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 4 | `service_scan(vpn)` | 4 | 0.0 | 27.0 | — |
| 5 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 6 | `host_discovery(vpn)` | 1 | 0.25 | 9.0 | — |
| 7 | `host_discovery(vpn)` | 1 | 0.25 | 9.0 | — |
| 8 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 9 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 10 | `host_discovery(server)` | 6 | 0.25 | 59.0 | — |
| 11 | `pivot(host24)` | 1 | 0.25 | 33.0 | — |
| 12 | `host_discovery(db)` | 4 | 0.5 | 39.0 | — |
| 13 | `service_scan(vpn)` | 2 | 0.5 | 7.0 | — |
| 14 | `service_scan(db)` | 5 | 0.5 | 32.0 | — |
| 15 | `service_scan(mgmt)` | 2 | 0.5 | 12.0 | — |
| 16 | `service_scan(vpn)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 17 | `service_scan(vpn)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 18 | `service_scan(vpn)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 19 | `subnet_discovery(vpn)` | 0 | 0.5 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **64**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2105**
Information plateau at steps: [16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
