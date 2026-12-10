# Episode story — ep_20261209T150733_dqn_s16

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 16

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.85** | Steps: **11**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.7273**
- Exploitation success: **True** | Facts/action: **3.5455**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `subnet_discovery(corp)` | 5 | 0.0 | 48.0 | — |
| 5 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(sink)` | 8 | 0.0 | 57.0 | — |
| 7 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 8 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 9 | `service_scan(corp)` | 4 | 0.0 | 17.0 | — |
| 10 | `service_scan(dc)` | 2 | 1.0 | 12.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **39**
First critical asset at step: **10**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
