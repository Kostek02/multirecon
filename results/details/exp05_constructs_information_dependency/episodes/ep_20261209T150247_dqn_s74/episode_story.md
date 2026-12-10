# Episode story — ep_20261209T150247_dqn_s74

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 74

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **10**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6**
- Exploitation success: **True** | Facts/action: **3.5**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 4 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(corp)` | 2 | 0.0 | 12.0 | — |
| 8 | `service_scan(secure)` | 6 | 1.0 | 42.0 | — |
| 9 | `service_scan(secure)` | 2 | 1.0 | 12.0 | — |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **35**
First critical asset at step: **8**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 2

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [5, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
