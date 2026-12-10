# Episode story — ep_20261209T145721_heuristic_s34

**Strategy:** heuristic | **Scenario:** sparse_observation_v1 | **Seed:** 34

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **11**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.3636**
- Exploitation success: **False** | Facts/action: **0.7273**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 2 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | R4 |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `service_scan(dmz)` | 3 | 0.0 | 17.0 | R3 |
| 5 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 6 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 7 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 8 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **8**
First critical asset at step: **8**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 3

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5455**
Information plateau at steps: [1, 6, 7, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
