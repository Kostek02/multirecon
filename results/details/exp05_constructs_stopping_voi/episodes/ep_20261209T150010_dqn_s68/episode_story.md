# Episode story — ep_20261209T150010_dqn_s68

**Strategy:** dqn | **Scenario:** stopping_voi | **Seed:** 68

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **1.0** | Steps: **6**
- Regret vs oracle: **2** steps
- Oracle alignment: **0.6667**
- Exploitation success: **True** | Facts/action: **1.8333**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 2 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `service_scan(internal)` | 2 | 1.0 | 12.0 | — |
| 5 | `subnet_discovery(internal)` | 2 | 1.0 | 28.0 | — |
| 6 | `service_scan(dmz)` | 2 | 1.0 | 12.0 | — |

## Knowledge growth

Total new facts discovered: **11**
First critical asset at step: **4**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 2

## Action justification

Baseline strategy — minimal reconnaissance.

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
