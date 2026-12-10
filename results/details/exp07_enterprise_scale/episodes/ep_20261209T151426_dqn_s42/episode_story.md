# Episode story — ep_20261209T151426_dqn_s42

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 42

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **21**
- Regret vs oracle: **11** steps
- Oracle alignment: **0.4762**
- Exploitation success: **True** | Facts/action: **3.381**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 8 | 0.0 | 57.0 | — |
| 4 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 7 | `host_discovery(server)` | 6 | 0.25 | 59.0 | — |
| 8 | `host_discovery(server)` | 2 | 0.5 | 19.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `service_scan(server)` | 7 | 0.5 | 32.0 | — |
| 11 | `subnet_discovery(db)` | 4 | 0.75 | 38.0 | — |
| 12 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 13 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 14 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 17 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 18 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 19 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 20 | `service_scan(db)` | 5 | 0.75 | 32.0 | — |
| 21 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **71**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **11** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4286**
Information plateau at steps: [12, 13, 14, 15, 16, 17, 18, 19, 21]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
