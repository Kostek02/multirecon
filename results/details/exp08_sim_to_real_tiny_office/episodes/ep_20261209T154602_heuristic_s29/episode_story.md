# Episode story — ep_20261209T154602_heuristic_s29

**Strategy:** heuristic | **Scenario:** tiny_office | **Seed:** 29

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **6**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.6667**
- Exploitation success: **True** | Facts/action: **1.5**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `host_discovery(dmz)` | 3 | 0.0 | 29.0 | R4 |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | R2 |
| 3 | `service_scan(dmz)` | 3 | 0.0 | 12.0 | R3 |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 39.0 | R4 |
| 5 | `service_scan(internal)` | 1 | 1.0 | 2.0 | R3 |
| 6 | `stop` | 0 | 1.0 | 0.0 | R1 |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

R1 catalogue complete | Steps after critical: 2

## Action justification

See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
