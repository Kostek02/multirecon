# Episode story — ep_20261209T150709_heuristic_s31

**Strategy:** heuristic | **Scenario:** deep_chain_v1 | **Seed:** 31

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **16**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **2.0625**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 2 | `host_discovery(dmz)` | 5 | 0.0 | 49.0 | R4 |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 5 | `service_scan(dmz)` | 5 | 0.0 | 22.0 | R3 |
| 6 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | R4 |
| 7 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | R2 |
| 8 | `service_scan(corp)` | 5 | 0.0 | 27.0 | R3 |
| 9 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 10 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | R4 |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | R2 |
| 12 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | R4 |
| 13 | `host_discovery(sink)` | 5 | 1.0 | 49.0 | R4 |
| 14 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **33**
First critical asset at step: **12**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 4

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [1, 14, 15, 16]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
