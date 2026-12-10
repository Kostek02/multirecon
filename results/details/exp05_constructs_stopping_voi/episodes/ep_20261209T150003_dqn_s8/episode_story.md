# Episode story — ep_20261209T150003_dqn_s8

**Strategy:** dqn | **Scenario:** stopping_voi | **Seed:** 8

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6** | Steps: **11**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.3636**
- Exploitation success: **False** | Facts/action: **0.8182**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 6 | `subnet_discovery(internal)` | 0 | 1.0 | -4.0 | redundant, plateau |
| 7 | `subnet_discovery(internal)` | 2 | 1.0 | 13.0 | — |
| 8 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **5**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 6

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4545**
Information plateau at steps: [3, 6, 8, 9, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
