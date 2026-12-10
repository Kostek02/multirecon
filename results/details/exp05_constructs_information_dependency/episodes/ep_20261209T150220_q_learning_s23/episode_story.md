# Episode story — ep_20261209T150220_q_learning_s23

**Strategy:** q_learning | **Scenario:** information_dependency_v2 | **Seed:** 23

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **21**
- Regret vs oracle: **15** steps
- Oracle alignment: **0.2857**
- Exploitation success: **False** | Facts/action: **1.2857**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | — |
| 3 | `service_scan(dmz)` | 3 | 0.0 | 22.0 | — |
| 4 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | — |
| 5 | `service_scan(corp)` | 5 | 0.0 | 32.0 | — |
| 6 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | — |
| 7 | `service_scan(ops)` | 4 | 0.0 | 17.0 | — |
| 8 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **27**
First pivot at step: **11**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **15** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.619**
Information plateau at steps: [8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
