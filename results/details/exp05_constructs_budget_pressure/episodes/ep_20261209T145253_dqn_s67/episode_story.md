# Episode story — ep_20261209T145253_dqn_s67

**Strategy:** dqn | **Scenario:** budget_pressure_v1 | **Seed:** 67

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **5**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **1.4**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `service_scan(dmz)` | 0 | 0.0 | 12.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `subnet_discovery(internal)` | 0 | 0.0 | 13.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **7**
First pivot at step: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4**
Information plateau at steps: [2, 5]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
