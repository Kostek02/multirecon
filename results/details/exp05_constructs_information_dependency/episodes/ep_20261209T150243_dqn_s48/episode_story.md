# Episode story — ep_20261209T150243_dqn_s48

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 48

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.875** | Steps: **10**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.6**
- Exploitation success: **True** | Facts/action: **3.3**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 5 | 0.0 | 42.0 | — |
| 3 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 4 | `service_scan(ops)` | 8 | 0.0 | 57.0 | — |
| 5 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(secure)` | 8 | 1.0 | 57.0 | — |
| 7 | `host_discovery(corp)` | 1 | 1.0 | 9.0 | — |
| 8 | `service_scan(dmz)` | 2 | 1.0 | 12.0 | — |
| 9 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **33**
First critical asset at step: **6**
First pivot at step: **5**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1**
Information plateau at steps: [9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
