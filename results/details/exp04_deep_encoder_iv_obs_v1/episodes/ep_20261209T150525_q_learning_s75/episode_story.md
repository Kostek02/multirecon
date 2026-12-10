# Episode story — ep_20261209T150525_q_learning_s75

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 75

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.7** | Steps: **14**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **2.7143**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(sink)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | — |
| 6 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 7 | `service_scan(corp)` | 5 | 0.0 | 22.0 | — |
| 8 | `subnet_discovery(sink)` | 2 | 0.0 | 18.0 | — |
| 9 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 10 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | — |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(dc)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | — |
| 14 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **38**
First critical asset at step: **13**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0714**
Information plateau at steps: [12]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
