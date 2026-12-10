# Episode story — ep_20261209T150725_q_learning_s57

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 57

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.2** | Steps: **19**
- Regret vs oracle: **11** steps
- Oracle alignment: **0.4211**
- Exploitation success: **False** | Facts/action: **1.1579**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `subnet_discovery(sink)` | 5 | 0.0 | 48.0 | — |
| 4 | `host_discovery(sink)` | 1 | 0.0 | 9.0 | — |
| 5 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | — |
| 8 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 9 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 11 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **22**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **11** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5263**
Information plateau at steps: [9, 11, 12, 13, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
