# Episode story — ep_20261209T150927_q_learning_s67

**Strategy:** q_learning | **Scenario:** tiny_office | **Seed:** 67

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **True** | Facts/action: **1.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 4 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `subnet_discovery(internal)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 7 | `subnet_discovery(internal)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 8 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 9 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **8**
First pivot at step: **5**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3333**
Information plateau at steps: [2, 6, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
