# Episode story — ep_20261209T151122_q_learning_s63

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 63

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **10**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6**
- Exploitation success: **True** | Facts/action: **1.8**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(user_lan)` | 4 | 0.0 | 27.0 | — |
| 5 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(user_lan)` | 2 | 0.0 | 12.0 | — |
| 8 | `subnet_discovery(server_lan)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 9 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **9**
First pivot at step: **3**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [5, 8]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
