# Episode story — ep_20261209T151128_q_learning_s100

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 100

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **7**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8571**
- Exploitation success: **True** | Facts/action: **2.5714**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | — |
| 6 | `service_scan(server_lan)` | 1 | 1.0 | 2.0 | — |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **5**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 2

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
