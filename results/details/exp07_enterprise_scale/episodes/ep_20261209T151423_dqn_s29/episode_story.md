# Episode story — ep_20261209T151423_dqn_s29

**Strategy:** dqn | **Scenario:** apex_enterprise_v1 | **Seed:** 29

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
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(vpn)` | 6 | 0.0 | 42.0 | — |
| 4 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(user)` | 16 | 0.25 | 117.0 | — |
| 7 | `host_discovery(server)` | 7 | 0.5 | 69.0 | — |
| 8 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 9 | `service_scan(server)` | 7 | 0.5 | 32.0 | — |
| 10 | `service_scan(db)` | 4 | 0.5 | 27.0 | — |
| 11 | `service_scan(mgmt)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 12 | `service_scan(mgmt)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 13 | `service_scan(mgmt)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 14 | `service_scan(mgmt)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 15 | `service_scan(mgmt)` | 0 | 0.5 | -5.0 | redundant, plateau |
| 16 | `service_scan(db)` | 5 | 0.75 | 42.0 | — |
| 17 | `subnet_discovery(db)` | 0 | 0.75 | -4.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **72**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3529**
Information plateau at steps: [11, 12, 13, 14, 15, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
