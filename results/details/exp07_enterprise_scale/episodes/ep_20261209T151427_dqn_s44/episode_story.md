# Episode story — ep_20261209T151427_dqn_s44

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 44

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **19**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.5263**
- Exploitation success: **True** | Facts/action: **3.9474**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 4 | `service_scan(vpn)` | 8 | 0.0 | 57.0 | — |
| 5 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 6 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 7 | `service_scan(user)` | 16 | 0.25 | 117.0 | — |
| 8 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `service_scan(server)` | 8 | 0.5 | 37.0 | — |
| 11 | `subnet_discovery(db)` | 4 | 0.75 | 38.0 | — |
| 12 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 13 | `subnet_discovery(mgmt)` | 1 | 0.75 | 8.0 | — |
| 14 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 17 | `service_scan(db)` | 5 | 0.75 | 32.0 | — |
| 18 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 19 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **75**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3158**
Information plateau at steps: [12, 14, 15, 16, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
