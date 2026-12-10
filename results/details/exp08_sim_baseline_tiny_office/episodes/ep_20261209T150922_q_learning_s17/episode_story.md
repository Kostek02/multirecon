# Episode story — ep_20261209T150922_q_learning_s17

**Strategy:** q_learning | **Scenario:** tiny_office | **Seed:** 17

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **10**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.4**
- Exploitation success: **True** | Facts/action: **0.9**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 1 | 0.0 | 24.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 5 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 6 | `service_scan(internal)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 7 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 8 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **4**
First pivot at step: **3**

## Stopping rationale

voluntary stop | Steps after critical: 6

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4**
Information plateau at steps: [5, 6, 7, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
