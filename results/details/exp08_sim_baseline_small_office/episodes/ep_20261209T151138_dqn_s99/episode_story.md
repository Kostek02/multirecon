# Episode story — ep_20261209T151138_dqn_s99

**Strategy:** dqn | **Scenario:** small_office | **Seed:** 99

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **9**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.6667**
- Exploitation success: **True** | Facts/action: **2.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 4 | 0.0 | 27.0 | — |
| 4 | `service_scan(user_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `service_scan(user_lan)` | 2 | 0.0 | 12.0 | — |
| 6 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(server_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 9 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **8**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2222**
Information plateau at steps: [4, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
