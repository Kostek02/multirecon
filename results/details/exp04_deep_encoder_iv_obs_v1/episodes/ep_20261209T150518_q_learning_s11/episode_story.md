# Episode story — ep_20261209T150518_q_learning_s11

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 11

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.7** | Steps: **13**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.6154**
- Exploitation success: **False** | Facts/action: **2.7692**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 8 | 0.0 | 57.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(corp)` | 5 | 0.0 | 49.0 | — |
| 7 | `service_scan(corp)` | 5 | 0.0 | 22.0 | — |
| 8 | `subnet_discovery(sink)` | 2 | 0.0 | 18.0 | — |
| 9 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 10 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 11 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 12 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **36**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1538**
Information plateau at steps: [12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
