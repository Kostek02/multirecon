# Episode story — ep_20261209T150211_heuristic_s64

**Strategy:** heuristic | **Scenario:** information_dependency_v2 | **Seed:** 64

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **False** | Facts/action: **3.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | R3 |
| 3 | `host_discovery(corp)` | 3 | 0.0 | 29.0 | R4 |
| 4 | `service_scan(corp)` | 0 | 0.0 | -5.0 | redundant, plateau, R3 |
| 5 | `service_scan(corp)` | 6 | 0.0 | 42.0 | R3 |
| 6 | `host_discovery(ops)` | 4 | 0.0 | 39.0 | R4 |
| 7 | `service_scan(ops)` | 4 | 0.0 | 17.0 | R3 |
| 8 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | R2 |
| 9 | `host_discovery(secure)` | 4 | 1.0 | 39.0 | R4 |
| 10 | `service_scan(secure)` | 2 | 1.0 | 7.0 | R3 |
| 11 | `stop` | 0 | 1.0 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **33**
First critical asset at step: **9**
First pivot at step: **8**

## Stopping rationale

R1 catalogue complete | Steps after critical: 2

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0909**
Information plateau at steps: [4]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
