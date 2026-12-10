# Episode story — ep_20261209T151135_dqn_s67

**Strategy:** dqn | **Scenario:** small_office | **Seed:** 67

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **12**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.5**
- Exploitation success: **True** | Facts/action: **1.5**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(user_lan)` | 6 | 0.0 | 42.0 | — |
| 5 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(server_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(server_lan)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(server_lan)` | 2 | 1.0 | 12.0 | — |
| 9 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 10 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 11 | `service_scan(dmz)` | 1 | 1.0 | 2.0 | — |
| 12 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **18**
First critical asset at step: **8**
First pivot at step: **3**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [6, 7, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
