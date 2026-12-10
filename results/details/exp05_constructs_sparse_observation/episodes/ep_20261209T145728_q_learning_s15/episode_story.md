# Episode story — ep_20261209T145728_q_learning_s15

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 15

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **8**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **0.875**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `subnet_discovery(dmz)` | 1 | 0.0 | 8.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **8**
First pivot at step: **5**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5**
Information plateau at steps: [2, 3, 6, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
