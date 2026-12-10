# Episode story — ep_20261209T145727_q_learning_s14

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 14

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **7**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **1.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **7**
First critical asset at step: **7**
First pivot at step: **5**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2857**
Information plateau at steps: [1, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
