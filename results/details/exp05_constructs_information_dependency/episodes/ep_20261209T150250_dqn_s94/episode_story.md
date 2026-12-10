# Episode story — ep_20261209T150250_dqn_s94

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 94

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **13**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.4615**
- Exploitation success: **True** | Facts/action: **2.6154**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 6 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |
| 7 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 8

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4615**
Information plateau at steps: [7, 8, 9, 10, 11, 12]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
