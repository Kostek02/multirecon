# Episode story — ep_20261209T151340_heuristic_s29

**Strategy:** heuristic | **Scenario:** apex_enterprise_v1 | **Seed:** 29

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.75** | Service: **1.0** | Steps: **16**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.625**
- Exploitation success: **True** | Facts/action: **3.6875**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 6 | 0.0 | 59.0 | R4 |
| 2 | `pivot(host02)` | 2 | 0.0 | 68.0 | R2 |
| 3 | `service_scan(dmz)` | 5 | 0.0 | 22.0 | R3 |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 5 | `host_discovery(mgmt)` | 5 | 0.25 | 49.0 | R4 |
| 6 | `service_scan(mgmt)` | 5 | 0.25 | 22.0 | R3 |
| 7 | `host_discovery(vpn)` | 3 | 0.25 | 29.0 | R4 |
| 8 | `service_scan(vpn)` | 5 | 0.25 | 27.0 | R3 |
| 9 | `pivot(host07)` | 2 | 0.25 | 68.0 | R2 |
| 10 | `host_discovery(server)` | 5 | 0.25 | 49.0 | R4 |
| 11 | `pivot(host24)` | 1 | 0.25 | 33.0 | R2 |
| 12 | `service_scan(server)` | 4 | 0.25 | 22.0 | R3 |
| 13 | `service_scan(server)` | 7 | 0.5 | 42.0 | R3 |
| 14 | `host_discovery(db)` | 4 | 0.75 | 39.0 | R4 |
| 15 | `service_scan(db)` | 4 | 0.75 | 27.0 | R3 |
| 16 | `stop` | 0 | 0.75 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **59**
First pivot at step: **2**

## Stopping rationale

R1 catalogue complete

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
