# Episode story — ep_20261209T145720_heuristic_s28

**Strategy:** heuristic | **Scenario:** sparse_observation_v1 | **Seed:** 28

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
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | R4 |
| 2 | `service_scan(dmz)` | 4 | 0.0 | 22.0 | R3 |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 24.0 | R4 |
| 5 | `service_scan(internal)` | 0 | 1.0 | -5.0 | redundant, plateau, R3 |
| 6 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 7 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 8 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **8**
First critical asset at step: **4**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 7

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6364**
Information plateau at steps: [5, 6, 7, 8, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
