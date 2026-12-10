# Episode story — ep_20261209T151120_q_learning_s50

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 50

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **8**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.75**
- Exploitation success: **True** | Facts/action: **2.25**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(server_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(server_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 8 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [5, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
