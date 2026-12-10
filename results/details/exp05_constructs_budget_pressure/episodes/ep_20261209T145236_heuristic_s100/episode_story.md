# Episode story — ep_20261209T145236_heuristic_s100

**Strategy:** heuristic | **Scenario:** budget_pressure_v1 | **Seed:** 100

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **10**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.4**
- Exploitation success: **False** | Facts/action: **0.8**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | R4 |
| 2 | `service_scan(dmz)` | 5 | 0.0 | 32.0 | R3 |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 24.0 | R4 |
| 5 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 6 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 7 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 8 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **8**
First critical asset at step: **4**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 6

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6**
Information plateau at steps: [5, 6, 7, 8, 9, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
