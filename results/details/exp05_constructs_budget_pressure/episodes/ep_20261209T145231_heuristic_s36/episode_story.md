# Episode story — ep_20261209T145231_heuristic_s36

**Strategy:** heuristic | **Scenario:** budget_pressure_v1 | **Seed:** 36

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.0** | Steps: **11**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.3636**
- Exploitation success: **False** | Facts/action: **0.0909**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 2 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | R4 |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 5 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 7 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 8 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **1**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.9091**
Information plateau at steps: [1, 3, 4, 5, 6, 7, 8, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
