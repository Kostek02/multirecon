# Episode story — ep_20261209T150738_dqn_s59

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 59

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.7** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **3.1667**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(corp)` | 5 | 0.0 | 49.0 | — |
| 5 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 8 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 9 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 10 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **38**
First critical asset at step: **12**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1667**
Information plateau at steps: [3, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
