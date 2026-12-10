# Episode story — ep_20261209T150732_dqn_s11

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 11

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.7** | Steps: **11**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.7273**
- Exploitation success: **False** | Facts/action: **3.2727**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `host_discovery(corp)` | 5 | 0.0 | 49.0 | — |
| 4 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 5 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 6 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 8 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 9 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 10 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 11 | `host_discovery(corp)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **36**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2727**
Information plateau at steps: [5, 6, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
