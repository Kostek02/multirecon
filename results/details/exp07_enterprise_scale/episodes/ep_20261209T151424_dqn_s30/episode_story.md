# Episode story — ep_20261209T151424_dqn_s30

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 30

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **16**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.625**
- Exploitation success: **True** | Facts/action: **4.625**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 4 | 0.0 | 27.0 | — |
| 4 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 5 | `service_scan(user)` | 12 | 0.0 | 87.0 | — |
| 6 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 7 | `service_scan(server)` | 14 | 0.5 | 102.0 | — |
| 8 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 9 | `service_scan(vpn)` | 4 | 0.5 | 27.0 | — |
| 10 | `service_scan(db)` | 4 | 0.5 | 27.0 | — |
| 11 | `service_scan(db)` | 5 | 0.75 | 42.0 | — |
| 12 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 13 | `service_scan(user)` | 4 | 0.75 | 27.0 | — |
| 14 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(db)` | 0 | 0.75 | -5.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **74**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1875**
Information plateau at steps: [14, 15, 16]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
