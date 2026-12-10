# Episode story — ep_20261209T150241_dqn_s32

**Strategy:** dqn | **Scenario:** information_dependency_v2 | **Seed:** 32

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.9375** | Steps: **11**
- Regret vs oracle: **5** steps
- Oracle alignment: **0.5455**
- Exploitation success: **True** | Facts/action: **3.0909**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 7 | 0.0 | 57.0 | — |
| 2 | `service_scan(corp)` | 7 | 0.0 | 57.0 | — |
| 3 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 4 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 5 | `pivot(bastion01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(corp)` | 1 | 0.0 | 9.0 | — |
| 7 | `service_scan(secure)` | 6 | 1.0 | 42.0 | — |
| 8 | `service_scan(ops)` | 2 | 1.0 | 12.0 | — |
| 9 | `service_scan(secure)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 10 | `service_scan(secure)` | 2 | 1.0 | 12.0 | — |
| 11 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **34**
First critical asset at step: **7**
First pivot at step: **5**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **5** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0909**
Information plateau at steps: [9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
