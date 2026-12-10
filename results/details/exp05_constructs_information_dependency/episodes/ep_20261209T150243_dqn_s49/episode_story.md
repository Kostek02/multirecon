# Episode story — ep_20261209T150243_dqn_s49

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 49

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **8**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.75**
- Exploitation success: **True** | Facts/action: **4.375**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 9 | 0.0 | 72.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(secure)` | 6 | 1.0 | 42.0 | — |
| 6 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 7 | `service_scan(secure)` | 2 | 1.0 | 12.0 | — |
| 8 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **35**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 3

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.125**
Information plateau at steps: [6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
