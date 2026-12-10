# Episode story — ep_20261209T150248_dqn_s81

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 81

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **15**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.4**
- Exploitation success: **True** | Facts/action: **2.2667**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(secure)` | 6 | 0.0 | 42.0 | — |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `service_scan(secure)` | 2 | 1.0 | 12.0 | — |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |
| 15 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **8**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 7

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4667**
Information plateau at steps: [6, 7, 9, 10, 11, 12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
