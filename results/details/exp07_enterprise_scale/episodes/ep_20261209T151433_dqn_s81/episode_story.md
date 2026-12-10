# Episode story — ep_20261209T151433_dqn_s81

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 81

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **17**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5882**
- Exploitation success: **True** | Facts/action: **4.1176**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 4 | `service_scan(mgmt)` | 6 | 0.25 | 42.0 | — |
| 5 | `host_discovery(vpn)` | 1 | 0.25 | 9.0 | — |
| 6 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 7 | `service_scan(user)` | 12 | 0.25 | 87.0 | — |
| 8 | `service_scan(server)` | 14 | 0.5 | 102.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `service_scan(db)` | 7 | 0.75 | 57.0 | — |
| 11 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 12 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 13 | `service_scan(vpn)` | 1 | 0.75 | 2.0 | — |
| 14 | `service_scan(db)` | 2 | 0.75 | 12.0 | — |
| 15 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **70**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1765**
Information plateau at steps: [15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
