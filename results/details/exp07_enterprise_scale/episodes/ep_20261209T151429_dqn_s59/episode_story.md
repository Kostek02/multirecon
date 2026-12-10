# Episode story — ep_20261209T151429_dqn_s59

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 59

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **3.5556**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 3 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 4 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 5 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 6 | `host_discovery(vpn)` | 1 | 0.25 | 9.0 | — |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 8 | `service_scan(user)` | 14 | 0.25 | 102.0 | — |
| 9 | `host_discovery(server)` | 8 | 0.5 | 79.0 | — |
| 10 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 11 | `service_scan(db)` | 9 | 0.75 | 72.0 | — |
| 12 | `service_scan(vpn)` | 1 | 0.75 | 2.0 | — |
| 13 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 14 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 15 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 16 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 17 | `service_scan(vpn)` | 0 | 0.75 | -5.0 | redundant, plateau |
| 18 | `host_discovery(db)` | 0 | 0.75 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **64**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3333**
Information plateau at steps: [13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
