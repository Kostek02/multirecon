# Episode story — ep_20261209T151418_dqn_s2

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 2

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **3.8333**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 8 | 0.0 | 57.0 | — |
| 4 | `service_scan(mgmt)` | 6 | 0.0 | 42.0 | — |
| 5 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 6 | `service_scan(user)` | 14 | 0.0 | 102.0 | — |
| 7 | `service_scan(server)` | 10 | 0.25 | 72.0 | — |
| 8 | `host_discovery(server)` | 2 | 0.25 | 19.0 | — |
| 9 | `subnet_discovery(server)` | 1 | 0.25 | 8.0 | — |
| 10 | `pivot(host24)` | 1 | 0.25 | 33.0 | — |
| 11 | `host_discovery(db)` | 3 | 0.5 | 29.0 | — |
| 12 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 13 | `service_scan(db)` | 4 | 0.75 | 27.0 | — |
| 14 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 15 | `service_scan(db)` | 2 | 0.75 | 12.0 | — |
| 16 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **69**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1667**
Information plateau at steps: [16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
