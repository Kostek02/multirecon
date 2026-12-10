# Episode story — ep_20261209T150742_dqn_s91

**Strategy:** dqn | **Scenario:** deep_chain_v1 | **Seed:** 91

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.75** | Steps: **11**
- Regret vs oracle: **3** steps
- Oracle alignment: **0.7273**
- Exploitation success: **False** | Facts/action: **3.3636**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 8 | 0.0 | 57.0 | — |
| 2 | `pivot(apex01)` | 1 | 0.0 | 33.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `subnet_discovery(corp)` | 5 | 0.0 | 48.0 | — |
| 5 | `pivot(bridge01)` | 1 | 0.0 | 33.0 | — |
| 6 | `service_scan(sink)` | 10 | 0.0 | 72.0 | — |
| 7 | `service_scan(corp)` | 3 | 0.0 | 12.0 | — |
| 8 | `service_scan(ops)` | 6 | 0.0 | 42.0 | — |
| 9 | `pivot(relay01)` | 1 | 0.0 | 33.0 | — |
| 10 | `service_scan(sink)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 11 | `host_discovery(sink)` | 1 | 0.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **37**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **3** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.0909**
Information plateau at steps: [10]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
