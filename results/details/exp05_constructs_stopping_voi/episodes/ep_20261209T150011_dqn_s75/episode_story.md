# Episode story — ep_20261209T150011_dqn_s75

**Strategy:** dqn | **Scenario:** stopping_voi | **Seed:** 75

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **7**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **1.4286**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `subnet_discovery(internal)` | 2 | 0.0 | 13.0 | — |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 5 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 3

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2857**
Information plateau at steps: [5, 6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
