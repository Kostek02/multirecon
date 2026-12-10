# Episode story — ep_20261209T151429_dqn_s57

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 57

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **3.9444**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `host_discovery(vpn)` | 4 | 0.25 | 39.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 16 | 0.25 | 117.0 | — |
| 7 | `host_discovery(server)` | 5 | 0.25 | 49.0 | — |
| 8 | `service_scan(server)` | 10 | 0.5 | 62.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `service_scan(db)` | 9 | 0.75 | 72.0 | — |
| 11 | `service_scan(vpn)` | 4 | 0.75 | 17.0 | — |
| 12 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 13 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 14 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **71**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3889**
Information plateau at steps: [12, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
