# Episode story — ep_20261209T151419_dqn_s9

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 9

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **3.7222**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.25 | 42.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 16 | 0.25 | 117.0 | — |
| 7 | `host_discovery(server)` | 6 | 0.5 | 59.0 | — |
| 8 | `service_scan(server)` | 8 | 0.5 | 42.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `subnet_discovery(db)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 11 | `subnet_discovery(db)` | 3 | 0.75 | 28.0 | — |
| 12 | `service_scan(db)` | 5 | 0.75 | 37.0 | — |
| 13 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 14 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **67**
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
Information plateau at steps: [10, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
