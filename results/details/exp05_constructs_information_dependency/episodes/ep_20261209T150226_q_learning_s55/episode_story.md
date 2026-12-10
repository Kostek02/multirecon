# Episode story — ep_20261209T150226_q_learning_s55

**Strategy:** q_learning | **Scenario:** information_dependency_v2 | **Seed:** 55

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.6875** | Steps: **19**
- Regret vs oracle: **13** steps
- Oracle alignment: **0.3158**
- Exploitation success: **False** | Facts/action: **1.3684**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `service_scan(dmz)` | 3 | 0.0 | 27.0 | — |
| 3 | `service_scan(corp)` | 9 | 0.0 | 72.0 | — |
| 4 | `subnet_discovery(corp)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 5 | `subnet_discovery(ops)` | 4 | 0.0 | 38.0 | — |
| 6 | `service_scan(ops)` | 3 | 0.0 | 12.0 | — |
| 7 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **26**
First pivot at step: **10**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **13** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.6842**
Information plateau at steps: [4, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
