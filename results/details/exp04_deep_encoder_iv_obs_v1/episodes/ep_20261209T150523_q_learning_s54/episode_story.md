# Episode story — ep_20261209T150523_q_learning_s54

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 54

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **11**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.7273**
- Exploitation success: **False** | Facts/action: **3.4545**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 10 | 0.0 | 72.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(sink)` | 2 | 0.0 | 12.0 | — |
| 7 | `subnet_discovery(corp)` | 3 | 0.0 | 28.0 | — |
| 8 | `service_scan(corp)` | 6 | 0.0 | 37.0 | — |
| 9 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 10 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | — |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |

## Knowledge growth

Total new facts discovered: **38**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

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
