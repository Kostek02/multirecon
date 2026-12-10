# Episode story — ep_20261209T150536_dqn_s62

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 62

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.45** | Steps: **10**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.8**
- Exploitation success: **False** | Facts/action: **2.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(corp)` | 6 | 0.0 | 42.0 | — |
| 4 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 6 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(ops)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 10 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **20**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5**
Information plateau at steps: [6, 7, 8, 9, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
