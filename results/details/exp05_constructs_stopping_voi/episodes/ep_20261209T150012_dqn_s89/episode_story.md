# Episode story — ep_20261209T150012_dqn_s89

**Strategy:** dqn | **Scenario:** stopping_voi | **Seed:** 89

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **True** | Facts/action: **1.1111**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(internal)` | 2 | 1.0 | 12.0 | — |
| 8 | `subnet_discovery(internal)` | 2 | 1.0 | 13.0 | — |
| 9 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **7**
First pivot at step: **6**

## Stopping rationale

voluntary stop | Steps after critical: 2

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3333**
Information plateau at steps: [2, 3, 4]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
