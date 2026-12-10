# Episode story — ep_20261209T150203_heuristic_s3

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 3

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.5** | Steps: **18**
- Regret vs oracle: **12** steps
- Oracle alignment: **0.3333**
- Exploitation success: **False** | Facts/action: **1.2222**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 3 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | R3 |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 5 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | R4 |
| 6 | `service_scan(corp)` | 2 | 0.0 | 7.0 | R3 |
| 7 | `service_scan(corp)` | 2 | 0.0 | 17.0 | R3 |
| 8 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 9 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | R4 |
| 10 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 11 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 12 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 13 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |
| 18 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **22**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **12** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5556**
Information plateau at steps: [2, 10, 11, 12, 13, 14, 15, 16, 17, 18]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
