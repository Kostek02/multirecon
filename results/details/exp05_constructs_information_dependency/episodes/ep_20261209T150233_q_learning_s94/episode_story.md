# Episode story — ep_20261209T150233_q_learning_s94

**Strategy:** q_learning | **Scenario:** information_dependency_v2 | **Seed:** 94

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6875** | Steps: **22**
- Regret vs oracle: **16** steps
- Oracle alignment: **0.2727**
- Exploitation success: **False** | Facts/action: **1.3636**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 5 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 8 | `host_discovery(secure)` | 3 | 0.0 | 29.0 | — |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `subnet_discovery(secure)` | 1 | 1.0 | 8.0 | — |
| 13 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 22 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **30**
First critical asset at step: **12**
First pivot at step: **7**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 10

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **16** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6818**
Information plateau at steps: [5, 6, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
