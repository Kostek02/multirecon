# Episode story — ep_20261209T145500_q_learning_s36

**Strategy:** q_learning | **Scenario:** false_positives_v1 | **Seed:** 36

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.0** | Steps: **13**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.3077**
- Exploitation success: **False** | Facts/action: **0.3846**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 0 | 0.0 | 12.0 | redundant, plateau |
| 2 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 6 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **5**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 8

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.7692**
Information plateau at steps: [1, 2, 6, 7, 8, 9, 10, 11, 12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
