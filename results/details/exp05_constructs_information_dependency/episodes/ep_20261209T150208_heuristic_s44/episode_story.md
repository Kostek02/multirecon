# Episode story — ep_20261209T150208_heuristic_s44

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 44

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6875** | Steps: **19**
- Regret vs oracle: **13** steps
- Oracle alignment: **0.3158**
- Exploitation success: **False** | Facts/action: **1.5263**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 3 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | R3 |
| 4 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | R4 |
| 5 | `service_scan(corp)` | 4 | 0.0 | 27.0 | R3 |
| 6 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 7 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | R4 |
| 8 | `service_scan(ops)` | 4 | 0.0 | 17.0 | R3 |
| 9 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | R2 |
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

Total new facts discovered: **29**
First critical asset at step: **10**
First pivot at step: **9**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 9

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **13** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5263**
Information plateau at steps: [2, 11, 12, 13, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
