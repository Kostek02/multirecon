# Episode story — ep_20261209T145516_dqn_s93

**Strategy:** dqn | **Scenario:** false_positives_v1 | **Seed:** 93

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **8**
- Regret vs oracle: **4** steps
- Oracle alignment: **0.5**
- Exploitation success: **False** | Facts/action: **1.375**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 57.0 | — |
| 2 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 5 | `host_discovery(honeypot)` | 1 | 1.0 | 24.0 | — |
| 6 | `service_scan(honeypot)` | 0 | 1.0 | -5.0 | redundant, plateau |
| 7 | `service_scan(honeypot)` | 1 | 1.0 | 2.0 | — |
| 8 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **11**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 4

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **4** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.125**
Information plateau at steps: [6]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
