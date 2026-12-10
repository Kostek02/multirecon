# Episode story — ep_20261209T151348_heuristic_s82

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 82

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **14**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.7143**
- Exploitation success: **True** | Facts/action: **4.0714**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 7 | 0.0 | 37.0 | R3 |
| 4 | `host_discovery(mgmt)` | 5 | 0.25 | 49.0 | R4 |
| 5 | `service_scan(mgmt)` | 5 | 0.25 | 22.0 | R3 |
| 6 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 7 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 8 | `service_scan(vpn)` | 5 | 0.25 | 27.0 | R3 |
| 9 | `host_discovery(server)` | 5 | 0.5 | 49.0 | R4 |
| 10 | `pivot(host24)` | 1 | 0.5 | 33.0 | R2 |
| 11 | `service_scan(server)` | 9 | 0.5 | 52.0 | R3 |
| 12 | `host_discovery(db)` | 4 | 0.75 | 39.0 | R4 |
| 13 | `service_scan(db)` | 4 | 0.75 | 27.0 | R3 |
| 14 | `stop` | 0 | 0.75 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **57**
First pivot at step: **2**

## Stopping rationale

R1 catalogue complete

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
