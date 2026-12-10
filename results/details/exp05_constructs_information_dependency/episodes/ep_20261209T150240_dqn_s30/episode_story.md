# Episode story — ep_20261209T150240_dqn_s30

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 30

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **7**
- Regret vs oracle: **1** steps
- Oracle alignment: **0.8571**
- Exploitation success: **True** | Facts/action: **4.7143**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 9 | 0.0 | 72.0 | — |
| 2 | `service_scan(corp)` | 5 | 0.0 | 42.0 | — |
| 3 | `host_discovery(corp)` | 2 | 0.0 | 19.0 | — |
| 4 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 5 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **33**
First critical asset at step: **6**
First pivot at step: **5**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **1** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0**

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
