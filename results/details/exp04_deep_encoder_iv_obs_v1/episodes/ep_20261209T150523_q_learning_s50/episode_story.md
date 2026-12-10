# Episode story — ep_20261209T150523_q_learning_s50

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 50

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.7** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **3.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `subnet_discovery(corp)` | 4 | 0.0 | 38.0 | — |
| 8 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 9 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 10 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 11 | `service_scan(ops)` | 4 | 0.0 | 22.0 | — |
| 12 | `stop` | 0 | 0.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **36**
First pivot at step: **4**

## Stopping rationale

voluntary stop

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0833**
Information plateau at steps: [2]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
