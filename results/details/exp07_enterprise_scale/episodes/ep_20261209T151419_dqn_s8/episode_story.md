# Episode story — ep_20261209T151419_dqn_s8

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 8

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **20**
- Regret vs oracle: **10** steps
- Oracle alignment: **0.5**
- Exploitation success: **True** | Facts/action: **3.45**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.25 | 42.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 7 | `host_discovery(server)` | 5 | 0.5 | 49.0 | — |
| 8 | `host_discovery(server)` | 2 | 0.5 | 19.0 | — |
| 9 | `service_scan(server)` | 8 | 0.5 | 42.0 | — |
| 10 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 11 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 12 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 13 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 14 | `host_discovery(mgmt)` | 0 | 0.5 | -3.0 | redundant, plateau |
| 15 | `service_scan(db)` | 9 | 0.75 | 72.0 | — |
| 16 | `service_scan(vpn)` | 2 | 0.75 | 12.0 | — |
| 17 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 19 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 20 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **69**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **10** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4**
Information plateau at steps: [11, 12, 13, 14, 17, 18, 19, 20]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
