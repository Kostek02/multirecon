# Episode story — ep_20261209T150540_dqn_s91

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 91

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.6** | Steps: **12**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6667**
- Exploitation success: **False** | Facts/action: **2.3333**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(corp)` | 10 | 0.0 | 72.0 | — |
| 5 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 7 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 8 | `subnet_discovery(ops)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 9 | `subnet_discovery(ops)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 10 | `subnet_discovery(ops)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 11 | `subnet_discovery(ops)` | 0 | 0.0 | -4.0 | redundant, plateau |
| 12 | `host_discovery(ops)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **28**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4167**
Information plateau at steps: [8, 9, 10, 11, 12]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
