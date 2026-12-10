# Episode story — ep_20261209T150209_heuristic_s54

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 54

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6875** | Steps: **17**
- Regret vs oracle: **11** steps
- Oracle alignment: **0.3529**
- Exploitation success: **False** | Facts/action: **1.7647**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `service_scan(dmz)` | 3 | 0.0 | 22.0 | R3 |
| 3 | `service_scan(dmz)` | 3 | 0.0 | 17.0 | R3 |
| 4 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 5 | `service_scan(corp)` | 4 | 0.0 | 22.0 | R3 |
| 6 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 7 | `service_scan(corp)` | 2 | 0.0 | 17.0 | R3 |
| 8 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 9 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | R4 |
| 10 | `service_scan(ops)` | 3 | 0.0 | 12.0 | R3 |
| 11 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | R2 |
| 12 | `host_discovery(secure)` | 4 | 1.0 | 39.0 | R4 |
| 13 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 14 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 15 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 16 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 17 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **30**
First critical asset at step: **12**
First pivot at step: **11**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 5

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **11** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4118**
Information plateau at steps: [6, 8, 13, 14, 15, 16, 17]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
