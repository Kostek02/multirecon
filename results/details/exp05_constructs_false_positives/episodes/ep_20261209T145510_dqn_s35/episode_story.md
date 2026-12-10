# Episode story — ep_20261209T145510_dqn_s35

**Strategy:** dqn | **Scenario:** false_positives_v1 | **Seed:** 35

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6** | Steps: **8**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **1.25**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 42.0 | — |
| 2 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 3 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 4 | `service_scan(dmz)` | 2 | 0.0 | 27.0 | — |
| 5 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | — |
| 6 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 7 | `host_discovery(honeypot)` | 1 | 1.0 | 9.0 | — |
| 8 | `host_discovery(internal)` | 0 | 1.0 | 14.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **6**
First pivot at step: **2**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 2

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [3, 8]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
