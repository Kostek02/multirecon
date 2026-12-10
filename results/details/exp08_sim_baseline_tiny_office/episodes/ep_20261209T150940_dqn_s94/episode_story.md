# Episode story — ep_20261209T150940_dqn_s94

**Strategy:** dqn | **Scenario:** tiny_office | **Seed:** 94

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **True** | Facts/action: **1.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `service_scan(internal)` | 0 | 0.0 | 12.0 | redundant, plateau |
| 6 | `service_scan(internal)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(internal)` | 2 | 1.0 | 27.0 | — |
| 8 | `service_scan(dmz)` | 4 | 1.0 | 22.0 | — |
| 9 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 2

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4444**
Information plateau at steps: [3, 4, 5, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
