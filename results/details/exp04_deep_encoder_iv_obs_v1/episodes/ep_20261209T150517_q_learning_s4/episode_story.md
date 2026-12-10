# Episode story — ep_20261209T150517_q_learning_s4

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 4

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.55** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **2.9167**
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
| 7 | `host_discovery(ops)` | 1 | 0.0 | 9.0 | — |
| 8 | `host_discovery(ops)` | 2 | 0.0 | 19.0 | — |
| 9 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 10 | `service_scan(dc)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 11 | `service_scan(dc)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 12 | `subnet_discovery(dc)` | 1 | 1.0 | 8.0 | — |

## Knowledge growth

Total new facts discovered: **35**
First critical asset at step: **12**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1667**
Information plateau at steps: [10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
