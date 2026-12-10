# Episode story — ep_20261209T150524_q_learning_s66

**Strategy:** q_learning | **Scenario:** deep_chain_v1 | **Seed:** 66

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.7** | Steps: **15**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.5333**
- Exploitation success: **False** | Facts/action: **2.0667**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(sink)` | 12 | 0.0 | 87.0 | — |
| 5 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 6 | `subnet_discovery(corp)` | 3 | 0.0 | 28.0 | — |
| 7 | `service_scan(corp)` | 4 | 0.0 | 22.0 | — |
| 8 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 14 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 15 | `host_discovery(sink)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **31**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5333**
Information plateau at steps: [8, 9, 10, 11, 12, 13, 14, 15]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
