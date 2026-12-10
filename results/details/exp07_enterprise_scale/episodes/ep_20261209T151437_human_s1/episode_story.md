# Episode story — ep_20261209T151437_human_s1

**Strategy:** oracle (scripted validator path) | **Scenario:** apex_enterprise_v1 | **Seed:** 1

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **10**
- Regret vs oracle: **0** steps
- Oracle alignment: **1.0**
- Exploitation success: **True** | Facts/action: **6.8**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 12 | 0.0 | 87.0 | — |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | — |
| 3 | `service_scan(mgmt)` | 10 | 0.25 | 72.0 | — |
| 4 | `service_scan(vpn)` | 4 | 0.25 | 27.0 | — |
| 5 | `pivot(host07)` | 2 | 0.25 | 68.0 | — |
| 6 | `service_scan(server)` | 16 | 0.5 | 117.0 | — |
| 7 | `service_scan(user)` | 14 | 0.5 | 102.0 | — |
| 8 | `pivot(host24)` | 1 | 0.5 | 33.0 | — |
| 9 | `service_scan(db)` | 7 | 0.75 | 57.0 | — |
| 10 | `stop` | 0 | 0.75 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **68**
First pivot at step: **2**

## Stopping rationale

voluntary stop

## Action justification

Scripted validator-optimal path — see campaign `reports/oracle_path.md`.

## Oracle comparison

Regret vs validator oracle: **0** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
