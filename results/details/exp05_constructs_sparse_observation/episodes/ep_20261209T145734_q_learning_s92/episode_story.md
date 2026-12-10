# Episode story — ep_20261209T145734_q_learning_s92

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 92

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.0** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **False** | Facts/action: **0.5556**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **5**
First critical asset at step: **8**
First pivot at step: **6**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5556**
Information plateau at steps: [1, 2, 3, 7, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
