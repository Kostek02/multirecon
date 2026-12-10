# Episode story — ep_20261209T145454_heuristic_s67

**Strategy:** heuristic | **Scenario:** false_positives_v1 | **Seed:** 67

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
| 1 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | R4 |
| 2 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 22.0 | R3 |
| 4 | `host_discovery(honeypot)` | 1 | 0.0 | 24.0 | R4 |
| 5 | `service_scan(honeypot)` | 1 | 0.0 | 17.0 | R3 |
| 6 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | R7 |
| 7 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 8 | `host_discovery(internal)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 9 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | R4 |
| 10 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau, R6 |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **9**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 1

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [8, 10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
