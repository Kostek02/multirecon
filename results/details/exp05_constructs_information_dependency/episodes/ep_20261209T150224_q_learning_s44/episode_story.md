# Episode story — ep_20261209T150224_q_learning_s44

**Strategy:** q_learning | **Scenario:** information_dependency_v2 | **Seed:** 44

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.6875** | Steps: **19**
- Regret vs oracle: **13** steps
- Oracle alignment: **0.3158**
- Exploitation success: **False** | Facts/action: **1.3158**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | — |
| 4 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 5 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 7 | `service_scan(corp)` | 5 | 0.0 | 32.0 | — |
| 8 | `subnet_discovery(ops)` | 4 | 0.0 | 38.0 | — |
| 9 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | — |
| 10 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `service_scan(ops)` | 3 | 0.0 | 12.0 | — |
| 12 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **25**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **13** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5789**
Information plateau at steps: [2, 5, 10, 12, 13, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
