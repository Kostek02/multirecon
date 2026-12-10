# Episode story — ep_20261209T151116_q_learning_s25

**Strategy:** q_learning | **Scenario:** small_office | **Seed:** 25

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.25** | Steps: **36**
- Regret vs oracle: **30** steps
- Oracle alignment: **0.1667**
- Exploitation success: **False** | Facts/action: **0.2778**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 3 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `subnet_discovery(user_lan)` | 3 | 0.0 | 28.0 | — |
| 6 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 16 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 17 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 18 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 19 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 20 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 21 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 22 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 23 | `host_discovery(user_lan)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 24 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 25 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 26 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 27 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 28 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 29 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 30 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 31 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 32 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 33 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 34 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 35 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 36 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **10**
First pivot at step: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **30** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.8611**
Information plateau at steps: [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
