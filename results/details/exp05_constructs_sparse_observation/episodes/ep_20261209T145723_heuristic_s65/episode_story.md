# Episode story — ep_20261209T145723_heuristic_s65

**Strategy:** heuristic | **Scenario:** sparse_observation_v1 | **Seed:** 65

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.25** | Steps: **9**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.4444**
- Exploitation success: **False** | Facts/action: **0.6667**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | R4 |
| 2 | `service_scan(dmz)` | 1 | 0.0 | 2.0 | R3 |
| 3 | `service_scan(dmz)` | 0 | 0.0 | 12.0 | redundant, plateau, R3 |
| 4 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 5 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | R6 |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 7 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 8 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **6**
First critical asset at step: **7**
First pivot at step: **6**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 2

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4444**
Information plateau at steps: [3, 4, 8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
