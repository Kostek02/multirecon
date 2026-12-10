# Episode story — ep_20261209T150519_q_learning_s21

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 21

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **15**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5333**
- Exploitation success: **False** | Facts/action: **2.6**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `subnet_discovery(corp)` | 3 | 0.0 | 28.0 | — |
| 6 | `service_scan(corp)` | 6 | 0.0 | 37.0 | — |
| 7 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 8 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 9 | `host_discovery(ops)` | 1 | 0.0 | 9.0 | — |
| 10 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 11 | `host_discovery(dc)` | 1 | 1.0 | 9.0 | — |
| 12 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(dc)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **39**
First critical asset at step: **11**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 4

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2667**
Information plateau at steps: [12, 13, 14, 15]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
