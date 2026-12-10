# Episode story — ep_20261209T151418_dqn_s3

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 3

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **19**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.5263**
- Exploitation success: **True** | Facts/action: **3.6842**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 5 | `service_scan(user)` | 14 | 0.0 | 102.0 | — |
| 6 | `service_scan(server)` | 10 | 0.0 | 72.0 | — |
| 7 | `host_discovery(mgmt)` | 3 | 0.0 | 29.0 | — |
| 8 | `pivot(host24)` | 1 | 0.0 | 33.0 | — |
| 9 | `service_scan(mgmt)` | 7 | 0.25 | 42.0 | — |
| 10 | `service_scan(server)` | 4 | 0.5 | 27.0 | — |
| 11 | `host_discovery(db)` | 4 | 0.75 | 39.0 | — |
| 12 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 13 | `service_scan(vpn)` | 2 | 0.75 | 12.0 | — |
| 14 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 16 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |
| 17 | `service_scan(db)` | 3 | 0.75 | 12.0 | — |
| 18 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 19 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **70**
First pivot at step: **2**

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
