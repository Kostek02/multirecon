# Episode story — ep_20261209T151120_q_learning_s51

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 51

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **32**
- Regret vs oracle: **26** steps
- Oracle alignment: **0.1875**
- Exploitation success: **True** | Facts/action: **0.5312**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(user_lan)` | 4 | 0.0 | 27.0 | — |
| 4 | `pivot(files01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(server_lan)` | 1 | 1.0 | 9.0 | — |
| 6 | `host_discovery(user_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(user_lan)` | 1 | 1.0 | 9.0 | — |
| 8 | `service_scan(server_lan)` | 1 | 1.0 | 2.0 | — |
| 9 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 22 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 23 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 24 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 25 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 26 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 27 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 28 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 29 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 30 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 31 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 32 | `host_discovery(server_lan)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **17**
First critical asset at step: **5**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 27

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **26** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.7812**
Information plateau at steps: [6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
