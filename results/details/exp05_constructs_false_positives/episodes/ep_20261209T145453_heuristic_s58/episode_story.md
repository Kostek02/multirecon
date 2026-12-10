# Episode story — ep_20261209T145453_heuristic_s58

**Strategy:** heuristic | **Scenario:** false_positives_v1 | **Seed:** 58

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6** | Steps: **10**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.4**
- Exploitation success: **False** | Facts/action: **1.0**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 34.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 1 | 0.0 | 17.0 | R3 |
| 4 | `service_scan(dmz)` | 3 | 0.0 | 17.0 | R3 |
| 5 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | R2 |
| 6 | `host_discovery(honeypot)` | 1 | 0.0 | 24.0 | R4 |
| 7 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 8 | `host_discovery(honeypot)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 9 | `host_discovery(honeypot)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |
| 10 | `host_discovery(honeypot)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **7**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 3

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3**
Information plateau at steps: [8, 9, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
