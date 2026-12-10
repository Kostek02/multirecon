# Episode story — ep_20261209T151423_dqn_s27

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 27

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **17**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5882**
- Exploitation success: **True** | Facts/action: **3.7647**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 5 | `service_scan(vpn)` | 8 | 0.0 | 57.0 | — |
| 6 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 8 | `service_scan(user)` | 12 | 0.25 | 87.0 | — |
| 9 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 10 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 11 | `service_scan(db)` | 9 | 0.75 | 72.0 | — |
| 12 | `service_scan(mgmt)` | 2 | 0.75 | 12.0 | — |
| 13 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 14 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `subnet_discovery(vpn)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **64**
First pivot at step: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3529**
Information plateau at steps: [2, 13, 14, 15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
