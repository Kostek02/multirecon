# Episode story — ep_20261209T145511_dqn_s44

**Strategy:** dqn | **Scenario:** false_positives_v1 | **Seed:** 44

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **1.0** | Service: **0.6** | Steps: **10**
- Regret vs oracle: **6** steps
- Oracle alignment: **0.4**
- Exploitation success: **False** | Facts/action: **1.0**
- Termination: **stop** (voluntary stop)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 4 | 0.0 | 57.0 | — |
| 2 | `pivot(decoy01)` | 1 | 0.0 | 33.0 | — |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 5 | `host_discovery(dmz)` | 1 | 0.0 | 9.0 | — |
| 6 | `pivot(jump01)` | 1 | 0.0 | 33.0 | — |
| 7 | `host_discovery(honeypot)` | 1 | 0.0 | 24.0 | — |
| 8 | `service_scan(honeypot)` | 1 | 0.0 | 2.0 | — |
| 9 | `host_discovery(internal)` | 1 | 1.0 | 9.0 | — |
| 10 | `stop` | 0 | 1.0 | 0.0 | — |

## Knowledge growth

Total new facts discovered: **10**
First critical asset at step: **9**
First pivot at step: **2**

## Stopping rationale

voluntary stop | Steps after critical: 1

## Action justification

Baseline strategy — minimal reconnaissance.

## Oracle comparison

Regret vs validator oracle: **6** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.2**
Information plateau at steps: [3, 4]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
