# Episode story — ep_20261209T145952_heuristic_s100

**Strategy:** heuristic | **Scenario:** stopping_voi | **Seed:** 100

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **11**
- Regret vs oracle: **7** steps
- Oracle alignment: **0.3636**
- Exploitation success: **True** | Facts/action: **0.8182**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 4 | 0.0 | 22.0 | R3 |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 5 | `service_scan(internal)` | 1 | 1.0 | 2.0 | R3 |
| 6 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R7 |
| 7 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R7 |
| 8 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R7 |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | 14.0 | redundant, plateau, R7 |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R7 |
| 11 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R7 |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 7

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **7** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.5455**
Information plateau at steps: [6, 7, 8, 9, 10, 11]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
