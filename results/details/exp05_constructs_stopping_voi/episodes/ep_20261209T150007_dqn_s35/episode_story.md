# Episode story — ep_20261209T150007_dqn_s35

**Strategy:** dqn | **Scenario:** stopping_voi | **Seed:** 35

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **7**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.5714**
- Exploitation success: **True** | Facts/action: **1.5714**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 2 | 1.0 | 12.0 | — |
| 4 | `subnet_discovery(internal)` | 0 | 1.0 | -4.0 | redundant, plateau |
| 5 | `subnet_discovery(internal)` | 2 | 1.0 | 13.0 | — |
| 6 | `service_scan(dmz)` | 2 | 1.0 | 12.0 | — |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **11**
First critical asset at step: **3**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1429**
Information plateau at steps: [4]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
