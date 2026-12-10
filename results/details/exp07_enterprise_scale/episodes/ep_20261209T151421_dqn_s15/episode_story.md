# Episode story — ep_20261209T151421_dqn_s15

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 15

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **3.8889**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 8 | 0.0 | 57.0 | — |
| 4 | `service_scan(vpn)` | 4 | 0.0 | 27.0 | — |
| 5 | `host_discovery(vpn)` | 2 | 0.0 | 19.0 | — |
| 6 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 7 | `service_scan(user)` | 8 | 0.0 | 57.0 | — |
| 8 | `service_scan(server)` | 12 | 0.25 | 87.0 | — |
| 9 | `host_discovery(server)` | 2 | 0.25 | 19.0 | — |
| 10 | `pivot(host24)` | 1 | 0.25 | 33.0 | — |
| 11 | `subnet_discovery(user)` | 3 | 0.25 | 28.0 | — |
| 12 | `service_scan(db)` | 7 | 0.5 | 57.0 | — |
| 13 | `service_scan(vpn)` | 2 | 0.5 | 7.0 | — |
| 14 | `service_scan(user)` | 5 | 0.5 | 27.0 | — |
| 15 | `service_scan(db)` | 2 | 0.5 | 12.0 | — |
| 16 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 17 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **70**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1111**
Information plateau at steps: [17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
