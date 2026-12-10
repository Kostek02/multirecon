# Episode story — ep_20261209T150519_q_learning_s18

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 18

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.85** | Steps: **13**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.6154**
- Exploitation success: **True** | Facts/action: **3.1538**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `subnet_discovery(corp)` | 5 | 0.0 | 48.0 | — |
| 6 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 7 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | — |
| 8 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 9 | `service_scan(dc)` | 2 | 1.0 | 12.0 | — |
| 10 | `service_scan(corp)` | 5 | 1.0 | 22.0 | — |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **41**
First critical asset at step: **9**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 4

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2308**
Information plateau at steps: [11, 12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
