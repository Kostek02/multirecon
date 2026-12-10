# Episode story — ep_20261209T150239_dqn_s27

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 27

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **True** | Facts/action: **3.1818**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 4 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 6 | `service_scan(ops)` | 2 | 0.0 | 12.0 | — |
| 7 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 8 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(corp)` | 2 | 0.0 | 12.0 | — |
| 10 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **35**
First critical asset at step: **10**
First pivot at step: **7**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1818**
Information plateau at steps: [4, 8]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
