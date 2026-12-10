# Episode story — ep_20261209T151122_q_learning_s61

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 61

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **7**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8571**
- Exploitation success: **False** | Facts/action: **2.4286**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(server_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | — |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **17**
First critical asset at step: **6**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1429**
Information plateau at steps: [5]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
