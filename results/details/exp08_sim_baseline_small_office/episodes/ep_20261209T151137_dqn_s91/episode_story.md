# Episode story — ep_20261209T151137_dqn_s91

**Strategy:** dqn | **Scenario:** small_office | **Seed:** 91

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **True** | Facts/action: **1.6364**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 6 | `service_scan(server_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 8 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 10 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2727**
Information plateau at steps: [6, 8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
