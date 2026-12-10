# Episode story — ep_20261209T145726_q_learning_s2

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 2

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **False** | Facts/action: **0.7778**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 7 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 8 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 2

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5556**
Information plateau at steps: [3, 4, 5, 8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
