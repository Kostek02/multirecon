# Episode story — ep_20261209T145238_q_learning_s26

**Strategy:** q_learning | **Scenario:** budget_pressure_v1 | **Seed:** 26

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
| 1 | `service_scan(dmz)` | 6 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(internal)` | 2 | 1.0 | 27.0 | — |
| 4 | `service_scan(dmz)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 6 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **9**
First critical asset at step: **3**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 3

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **2** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3333**
Information plateau at steps: [4, 5]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
