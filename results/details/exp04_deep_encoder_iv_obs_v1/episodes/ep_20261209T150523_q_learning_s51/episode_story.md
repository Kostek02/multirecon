# Episode story — ep_20261209T150523_q_learning_s51

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 51

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **3.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 10 | 0.0 | 72.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(sink)` | 10 | 0.0 | 72.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(sink)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 6 | `service_scan(sink)` | 2 | 0.0 | 12.0 | — |
| 7 | `subnet_discovery(corp)` | 3 | 0.0 | 28.0 | — |
| 8 | `service_scan(corp)` | 5 | 0.0 | 27.0 | — |
| 9 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 10 | `host_discovery(ops)` | 1 | 0.0 | 9.0 | — |
| 11 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 12 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **36**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1667**
Information plateau at steps: [5, 12]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
