# Episode story — ep_20261209T151436_dqn_s95

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 95

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **17**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5882**
- Exploitation success: **True** | Facts/action: **4.2353**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 4 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 5 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 6 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 8 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 9 | `host_discovery(server)` | 7 | 0.5 | 69.0 | — |
| 10 | `service_scan(server)` | 7 | 0.5 | 37.0 | — |
| 11 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 12 | `subnet_discovery(db)` | 3 | 0.5 | 28.0 | — |
| 13 | `service_scan(vpn)` | 2 | 0.5 | 12.0 | — |
| 14 | `service_scan(db)` | 6 | 0.75 | 42.0 | — |
| 15 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **72**
First pivot at step: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2353**
Information plateau at steps: [2, 15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
