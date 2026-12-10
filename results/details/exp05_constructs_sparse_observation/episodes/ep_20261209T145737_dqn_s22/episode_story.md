# Episode story — ep_20261209T145737_dqn_s22

**Strategy:** dqn | **Scenario:** sparse_observation_v1 | **Seed:** 22

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.5** | Steps: **7**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.5714**
- Exploitation success: **False** | Facts/action: **0.8571**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 27.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 5 | `host_discovery(internal)` | 0 | 0.0 | 14.0 | redundant, plateau |
| 6 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 7 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **6**
First critical asset at step: **6**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.4286**
Information plateau at steps: [3, 4, 5]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
