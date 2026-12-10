# Episode story — ep_20261209T150516_heuristic_s90

**Strategy:** heuristic | **Scenario:** deep_chain_v1 | **Seed:** 90

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.45** | Steps: **17**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.4706**
- Exploitation success: **False** | Facts/action: **1.7059**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `service_scan(dmz)` | 5 | 0.0 | 22.0 | R3 |
| 5 | `host_discovery(corp)` | 5 | 0.0 | 49.0 | R4 |
| 6 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | R2 |
| 7 | `service_scan(corp)` | 4 | 0.0 | 17.0 | R3 |
| 8 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 9 | `host_discovery(ops)` | 1 | 0.0 | 9.0 | R4 |
| 10 | `host_discovery(sink)` | 6 | 0.0 | 59.0 | R4 |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **29**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4706**
Information plateau at steps: [8, 11, 12, 13, 14, 15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
