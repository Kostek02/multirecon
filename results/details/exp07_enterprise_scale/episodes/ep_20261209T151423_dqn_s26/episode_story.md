# Episode story — ep_20261209T151423_dqn_s26

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 26

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **18**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5556**
- Exploitation success: **True** | Facts/action: **4.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 4 | 0.0 | 27.0 | — |
| 4 | `pivot(host07)` | 2 | 0.0 | 68.0 | — |
| 5 | `service_scan(user)` | 10 | 0.0 | 72.0 | — |
| 6 | `service_scan(mgmt)` | 8 | 0.25 | 57.0 | — |
| 7 | `service_scan(user)` | 4 | 0.25 | 27.0 | — |
| 8 | `service_scan(server)` | 16 | 0.5 | 117.0 | — |
| 9 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 10 | `service_scan(db)` | 6 | 0.5 | 42.0 | — |
| 11 | `service_scan(vpn)` | 4 | 0.5 | 27.0 | — |
| 12 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 13 | `subnet_discovery(mgmt)` | 1 | 0.5 | 8.0 | — |
| 14 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 15 | `subnet_discovery(mgmt)` | 0 | 0.5 | -4.0 | redundant, plateau |
| 16 | `service_scan(mgmt)` | 1 | 0.5 | 2.0 | — |
| 17 | `service_scan(db)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 18 | `host_discovery(db)` | 1 | 0.75 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **72**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2222**
Information plateau at steps: [12, 14, 15, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
