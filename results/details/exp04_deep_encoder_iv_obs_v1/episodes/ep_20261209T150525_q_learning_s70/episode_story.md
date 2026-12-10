# Episode story — ep_20261209T150525_q_learning_s70

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 70

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **10**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **3.4**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 10 | 0.0 | 72.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(sink)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(sink)` | 2 | 0.0 | 12.0 | — |
| 8 | `subnet_discovery(corp)` | 3 | 0.0 | 28.0 | — |
| 9 | `service_scan(corp)` | 6 | 0.0 | 37.0 | — |
| 10 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1**
Information plateau at steps: [6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
