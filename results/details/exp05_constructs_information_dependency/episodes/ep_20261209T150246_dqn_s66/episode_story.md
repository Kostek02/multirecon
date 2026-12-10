# Episode story — ep_20261209T150246_dqn_s66

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 66

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **True** | Facts/action: **3.0909**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(secure)` | 3 | 1.0 | 29.0 | — |
| 6 | `service_scan(secure)` | 4 | 1.0 | 22.0 | — |
| 7 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |
| 8 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(secure)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `service_scan(secure)` | 1 | 1.0 | 2.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 6

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1818**
Information plateau at steps: [8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
