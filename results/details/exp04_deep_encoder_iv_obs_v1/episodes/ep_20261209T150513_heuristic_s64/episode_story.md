# Episode story — ep_20261209T150513_heuristic_s64

**Strategy:** heuristic | **Scenario:** deep_chain_v1 | **Seed:** 64

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **18**
- Regret vs oracle: **10** steps
- Oracle alignment: **0.4444**
- Exploitation success: **False** | Facts/action: **1.8889**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 7 | 0.0 | 42.0 | R3 |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 5 | `host_discovery(corp)` | 5 | 0.0 | 49.0 | R4 |
| 6 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | R2 |
| 7 | `service_scan(corp)` | 5 | 0.0 | 22.0 | R3 |
| 8 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | R4 |
| 9 | `pivot(relay01)` | 1 | 0.0 | 33.0 | R2 |
| 10 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | R4 |
| 11 | `host_discovery(sink)` | 0 | 1.0 | -3.0 | redundant, plateau, R4 |
| 12 | `host_discovery(sink)` | 6 | 1.0 | 59.0 | R4 |
| 13 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **10**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 8

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **10** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3889**
Information plateau at steps: [11, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
