# Episode story — ep_20261209T150249_dqn_s88

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 88

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **14**
- Regret vs oracle: **8** steps
- Oracle alignment: **0.4286**
- Exploitation success: **True** | Facts/action: **2.4286**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(secure)` | 4 | 1.0 | 27.0 | — |
| 6 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(dmz)` | 2 | 1.0 | 12.0 | — |
| 8 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(ops)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `service_scan(secure)` | 4 | 1.0 | 27.0 | — |
| 13 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |
| 14 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 9

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **8** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3571**
Information plateau at steps: [6, 8, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
