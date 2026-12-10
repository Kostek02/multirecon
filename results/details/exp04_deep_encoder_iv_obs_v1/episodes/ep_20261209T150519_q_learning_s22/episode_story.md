# Episode story — ep_20261209T150519_q_learning_s22

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 22

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.65** | Steps: **13**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.6154**
- Exploitation success: **False** | Facts/action: **2.6923**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(sink)` | 8 | 0.0 | 57.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | — |
| 8 | `host_discovery(corp)` | 2 | 0.0 | 19.0 | — |
| 9 | `service_scan(corp)` | 4 | 0.0 | 17.0 | — |
| 10 | `host_discovery(sink)` | 2 | 0.0 | 19.0 | — |
| 11 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | — |
| 13 | `stop` | 0 | 0.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **35**
First pivot at step: **4**

## Stopping rationale

voluntary stop

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0769**
Information plateau at steps: [2]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
