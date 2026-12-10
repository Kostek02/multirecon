# Episode story — ep_20261209T151432_dqn_s74

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 74

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **17**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5882**
- Exploitation success: **True** | Facts/action: **4.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.25 | 42.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 8 | 0.25 | 57.0 | — |
| 7 | `service_scan(user)` | 8 | 0.25 | 57.0 | — |
| 8 | `service_scan(server)` | 14 | 0.5 | 102.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `subnet_discovery(db)` | 4 | 0.75 | 38.0 | — |
| 11 | `service_scan(db)` | 5 | 0.75 | 32.0 | — |
| 12 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 13 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 14 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(mgmt)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **68**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2941**
Information plateau at steps: [13, 14, 15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
