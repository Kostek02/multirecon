# Episode story — ep_20261209T145730_q_learning_s43

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 43

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **8**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.5**
- Exploitation success: **True** | Facts/action: **1.125**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 2 | 1.0 | 12.0 | — |
| 4 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 1 | 1.0 | 9.0 | — |
| 6 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 7 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 8 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **3**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 5

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [4, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
