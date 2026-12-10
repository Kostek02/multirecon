# Episode story — ep_20261209T150236_dqn_s5

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 5

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8125** | Steps: **12**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.5**
- Exploitation success: **True** | Facts/action: **2.6667**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 5 | 0.0 | 42.0 | — |
| 3 | `host_discovery(corp)` | 2 | 0.0 | 19.0 | — |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 6 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(ops)` | 2 | 0.0 | 12.0 | — |
| 10 | `service_scan(secure)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 11 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 12 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **32**
First critical asset at step: **11**
First pivot at step: **6**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [7, 8, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
