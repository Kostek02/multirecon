# Episode story — ep_20261209T150209_heuristic_s51

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 51

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.4375** | Steps: **18**
- Regret vs oracle: **12** steps
- Oracle alignment: **0.3333**
- Exploitation success: **False** | Facts/action: **1.1111**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | R3 |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 5 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 6 | `service_scan(corp)` | 4 | 0.0 | 32.0 | R3 |
| 7 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 8 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 9 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | R4 |
| 10 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **20**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **12** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6111**
Information plateau at steps: [3, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
