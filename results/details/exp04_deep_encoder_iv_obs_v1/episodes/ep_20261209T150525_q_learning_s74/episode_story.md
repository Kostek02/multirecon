# Episode story — ep_20261209T150525_q_learning_s74

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 74

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.55** | Steps: **10**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **3.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `service_scan(sink)` | 10 | 0.0 | 72.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `service_scan(sink)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(sink)` | 2 | 0.0 | 12.0 | — |
| 9 | `subnet_discovery(corp)` | 5 | 0.0 | 48.0 | — |
| 10 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |

## Knowledge growth

Total new facts discovered: **30**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [4, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
