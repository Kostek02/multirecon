# Episode story — ep_20261209T150527_q_learning_s95

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 95

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **11**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.7273**
- Exploitation success: **True** | Facts/action: **3.5455**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `subnet_discovery(corp)` | 5 | 0.0 | 48.0 | — |
| 7 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 8 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | — |
| 9 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 10 | `service_scan(dc)` | 2 | 1.0 | 12.0 | — |
| 11 | `service_scan(corp)` | 3 | 1.0 | 12.0 | — |

## Knowledge growth

Total new facts discovered: **39**
First critical asset at step: **10**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 1

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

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
