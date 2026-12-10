# Episode story — ep_20261209T145731_q_learning_s51

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 51

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.5** | Steps: **5**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **1.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 5 | `stop` | 0 | 0.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **5**
First pivot at step: **2**

## Stopping rationale

voluntary stop

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4**
Information plateau at steps: [3, 4]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
