# Episode story — ep_20261209T150922_q_learning_s20

**Strategy:** q_learning | **Scenario:** tiny_office | **Seed:** 20

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **12**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.3333**
- Exploitation success: **True** | Facts/action: **0.75**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `subnet_discovery(internal)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 4 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 5 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 6 | `service_scan(internal)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(dmz)` | 2 | 1.0 | 12.0 | — |
| 8 | `host_discovery(internal)` | 0 | 1.0 | 14.0 | redundant, plateau |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `service_scan(internal)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 12 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 8

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5833**
Information plateau at steps: [3, 5, 6, 8, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
