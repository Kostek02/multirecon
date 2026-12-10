# Episode story — ep_20261209T150935_dqn_s36

**Strategy:** dqn | **Scenario:** tiny_office | **Seed:** 36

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
| 1 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 2 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 3 | `service_scan(dmz)` | 5 | 0.0 | 32.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(internal)` | 2 | 1.0 | 14.0 | — |
| 6 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **5**
First pivot at step: **4**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.1667**
Information plateau at steps: [1]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
