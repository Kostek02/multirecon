# Episode story — ep_20261209T150236_dqn_s3

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 3

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **13**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.4615**
- Exploitation success: **True** | Facts/action: **2.6154**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 3 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 4 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 5 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 7 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 8 | `service_scan(ops)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 9 | `service_scan(ops)` | 2 | 1.0 | 12.0 | — |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(corp)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **6**
First pivot at step: **5**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 7

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4615**
Information plateau at steps: [2, 7, 8, 10, 11, 12]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
