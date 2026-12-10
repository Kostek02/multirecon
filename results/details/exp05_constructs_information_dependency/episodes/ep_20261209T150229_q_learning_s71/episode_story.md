# Episode story — ep_20261209T150229_q_learning_s71

**Strategy:** q_learning | **Scenario:** information_dependency_v2 | **Seed:** 71

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.5625** | Steps: **24**
- Regret vs oracle: **18** steps
- Oracle alignment: **0.25**
- Exploitation success: **False** | Facts/action: **0.9167**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | — |
| 3 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `service_scan(corp)` | 4 | 0.0 | 27.0 | — |
| 5 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 6 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 7 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 22 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 23 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 24 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **22**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **18** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.7917**
Information plateau at steps: [3, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
