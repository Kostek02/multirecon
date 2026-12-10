# Episode story — ep_20261209T145252_dqn_s58

**Strategy:** dqn | **Scenario:** budget_pressure_v1 | **Seed:** 58

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.75** | Steps: **5**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **1.6**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 5 | `subnet_discovery(internal)` | 1 | 1.0 | 8.0 | — |

## Knowledge growth

Total new facts discovered: **8**
First critical asset at step: **5**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [3]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
