# Episode story — ep_20261209T150526_q_learning_s85

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 85

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.65** | Steps: **13**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.6154**
- Exploitation success: **False** | Facts/action: **2.8462**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `subnet_discovery(corp)` | 4 | 0.0 | 38.0 | — |
| 7 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 8 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 9 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 10 | `service_scan(ops)` | 3 | 0.0 | 17.0 | — |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | — |
| 13 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **37**
First critical asset at step: **12**
First pivot at step: **3**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
