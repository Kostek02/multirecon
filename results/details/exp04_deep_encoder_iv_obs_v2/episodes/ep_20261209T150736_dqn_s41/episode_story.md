# Episode story — ep_20261209T150736_dqn_s41

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 41

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **True** | Facts/action: **3.25**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 4 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(corp)` | 4 | 0.0 | 39.0 | — |
| 7 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 8 | `service_scan(corp)` | 4 | 0.0 | 22.0 | — |
| 9 | `service_scan(ops)` | 4 | 0.0 | 27.0 | — |
| 10 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 11 | `service_scan(dc)` | 2 | 1.0 | 12.0 | — |
| 12 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **39**
First critical asset at step: **11**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
