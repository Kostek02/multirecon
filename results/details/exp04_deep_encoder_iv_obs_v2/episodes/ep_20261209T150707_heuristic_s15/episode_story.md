# Episode story — ep_20261209T150707_heuristic_s15

**Strategy:** heuristic | **Scenario:** deep_chain_v1 | **Seed:** 15

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.45** | Steps: **14**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **2.2857**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `service_scan(dmz)` | 4 | 0.0 | 22.0 | R3 |
| 5 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 6 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 7 | `host_discovery(corp)` | 2 | 0.0 | 19.0 | R4 |
| 8 | `service_scan(corp)` | 6 | 0.0 | 37.0 | R3 |
| 9 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | R2 |
| 10 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | R4 |
| 11 | `host_discovery(sink)` | 6 | 0.0 | 59.0 | R4 |
| 12 | `host_discovery(ops)` | 1 | 0.0 | 9.0 | R6 |
| 13 | `pivot(relay01)` | 1 | 0.0 | 33.0 | R2 |
| 14 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | R4 |

## Knowledge growth

Total new facts discovered: **32**
First critical asset at step: **14**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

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
