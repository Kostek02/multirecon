# Episode story — ep_20261209T150207_heuristic_s37

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 37

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **19**
- Regret vs oracle: **13** steps
- Oracle alignment: **0.3158**
- Exploitation success: **False** | Facts/action: **1.6316**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `service_scan(dmz)` | 5 | 0.0 | 32.0 | R3 |
| 3 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 4 | `service_scan(corp)` | 6 | 0.0 | 42.0 | R3 |
| 5 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | R4 |
| 6 | `service_scan(ops)` | 3 | 0.0 | 12.0 | R3 |
| 7 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | R2 |
| 8 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 9 | `service_scan(ops)` | 1 | 0.0 | 2.0 | R3 |
| 10 | `host_discovery(secure)` | 4 | 1.0 | 39.0 | R4 |
| 11 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 12 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 13 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 19 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **31**
First critical asset at step: **10**
First pivot at step: **7**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 9

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **13** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5263**
Information plateau at steps: [8, 11, 12, 13, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
