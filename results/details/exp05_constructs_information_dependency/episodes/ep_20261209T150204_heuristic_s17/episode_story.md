# Episode story — ep_20261209T150204_heuristic_s17

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 17

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.6875** | Steps: **22**
- Regret vs oracle: **16** steps
- Oracle alignment: **0.2727**
- Exploitation success: **False** | Facts/action: **1.0909**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | R3 |
| 3 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 4 | `service_scan(corp)` | 5 | 0.0 | 37.0 | R3 |
| 5 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 6 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | R4 |
| 7 | `service_scan(ops)` | 4 | 0.0 | 22.0 | R3 |
| 8 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 9 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 10 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 14 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 20 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 21 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |
| 22 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R7 |

## Knowledge growth

Total new facts discovered: **24**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **16** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6818**
Information plateau at steps: [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
