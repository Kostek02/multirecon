# Episode story — ep_20261209T150712_heuristic_s59

**Strategy:** heuristic | **Scenario:** deep_chain_v1 | **Seed:** 59

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.45** | Steps: **16**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **2.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 4 | `service_scan(dmz)` | 7 | 0.0 | 42.0 | R3 |
| 5 | `pivot(apex01)` | 1 | 0.0 | 33.0 | R2 |
| 6 | `host_discovery(corp)` | 2 | 0.0 | 19.0 | R4 |
| 7 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | R2 |
| 8 | `service_scan(corp)` | 7 | 0.0 | 47.0 | R3 |
| 9 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | R4 |
| 10 | `pivot(relay01)` | 1 | 0.0 | 33.0 | R2 |
| 11 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | R4 |
| 12 | `host_discovery(sink)` | 5 | 1.0 | 49.0 | R4 |
| 13 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **32**
First critical asset at step: **11**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 5

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3125**
Information plateau at steps: [3, 13, 14, 15, 16]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
