# Episode story — ep_20261209T151114_q_learning_s8

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 8

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **9**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **1.8889**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(server_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | — |
| 8 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 9 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **17**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 2

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1111**
Information plateau at steps: [6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
