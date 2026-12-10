# Episode story — ep_20261209T145509_dqn_s31

**Strategy:** dqn | **Scenario:** false_positives_v1 | **Seed:** 31

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **8**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **1.375**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 0 | 0.0 | -5.0 | redundant, plateau |
| 2 | `service_scan(dmz)` | 6 | 0.0 | 57.0 | — |
| 3 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | — |
| 4 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 5 | `host_discovery(honeypot)` | 1 | 0.0 | 9.0 | — |
| 6 | `service_scan(honeypot)` | 1 | 0.0 | 2.0 | — |
| 7 | `host_discovery(internal)` | 0 | 0.0 | 14.0 | redundant, plateau |
| 8 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |

## Knowledge growth

Total new facts discovered: **11**
First critical asset at step: **8**
First pivot at step: **3**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance. | Steps after critical: 0

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.25**
Information plateau at steps: [1, 7]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
