# Episode story — ep_20261209T150206_heuristic_s31

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 31

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8125** | Steps: **12**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **2.6667**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau, R4 |
| 2 | `host_discovery(dmz)` | 4 | 0.0 | 39.0 | R4 |
| 3 | `service_scan(dmz)` | 5 | 0.0 | 32.0 | R3 |
| 4 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 5 | `service_scan(corp)` | 5 | 0.0 | 37.0 | R3 |
| 6 | `service_scan(corp)` | 1 | 0.0 | 2.0 | R3 |
| 7 | `host_discovery(ops)` | 3 | 0.0 | 29.0 | R4 |
| 8 | `service_scan(ops)` | 5 | 0.0 | 27.0 | R3 |
| 9 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | R2 |
| 10 | `host_discovery(secure)` | 4 | 1.0 | 39.0 | R4 |
| 11 | `service_scan(secure)` | 1 | 1.0 | 2.0 | R3 |
| 12 | `stop` | 0 | 1.0 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **32**
First critical asset at step: **10**
First pivot at step: **9**

## Stopping rationale

R1 catalogue complete | Steps after critical: 2

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0833**
Information plateau at steps: [1]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
