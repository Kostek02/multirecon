# Episode story — ep_20261209T145739_dqn_s35

**Strategy:** dqn | **Scenario:** sparse_observation_v1 | **Seed:** 35

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **7**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **0.8571**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 2 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **6**
First critical asset at step: **7**
First pivot at step: **5**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4286**
Information plateau at steps: [1, 2, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
