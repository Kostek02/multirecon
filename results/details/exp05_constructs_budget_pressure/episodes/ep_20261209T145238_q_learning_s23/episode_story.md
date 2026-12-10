# Episode story — ep_20261209T145238_q_learning_s23

**Strategy:** q_learning | **Scenario:** budget_pressure_v1 | **Seed:** 23

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **6**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **1.1667**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 2 | `subnet_discovery(dmz)` | 1 | 0.0 | 8.0 | — |
| 3 | `service_scan(dmz)` | 3 | 0.0 | 32.0 | — |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 5 | `subnet_discovery(dmz)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |

## Knowledge growth

Total new facts discovered: **7**
First pivot at step: **6**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3333**
Information plateau at steps: [4, 5]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
