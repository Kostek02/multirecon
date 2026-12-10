# Episode story — ep_20261209T145509_dqn_s30

**Strategy:** dqn | **Scenario:** false_positives_v1 | **Seed:** 30

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.8** | Steps: **10**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.4**
- Exploitation success: **False** | Facts/action: **1.1**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 6 | 0.0 | 57.0 | — |
| 2 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | — |
| 3 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 4 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 5 | `host_discovery(honeypot)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(honeypot)` | 1 | 1.0 | 9.0 | — |
| 7 | `service_scan(honeypot)` | 1 | 1.0 | 2.0 | — |
| 8 | `host_discovery(internal)` | 0 | 1.0 | 14.0 | redundant, plateau |
| 9 | `host_discovery(internal)` | 0 | 1.0 | -3.0 | redundant, plateau |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **11**
First critical asset at step: **4**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 6

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.3**
Information plateau at steps: [5, 8, 9]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
