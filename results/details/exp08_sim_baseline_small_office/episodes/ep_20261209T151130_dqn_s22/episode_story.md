# Episode story — ep_20261209T151130_dqn_s22

**Strategy:** dqn | **Scenario:** small_office | **Seed:** 22

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **True** | Facts/action: **1.5455**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(user_lan)` | 2 | 0.0 | 12.0 | — |
| 5 | `service_scan(user_lan)` | 2 | 0.0 | 12.0 | — |
| 6 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 8 | `service_scan(user_lan)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(user_lan)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 10 | `service_scan(user_lan)` | 2 | 1.0 | 12.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **17**
First critical asset at step: **7**
First pivot at step: **3**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1818**
Information plateau at steps: [8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
