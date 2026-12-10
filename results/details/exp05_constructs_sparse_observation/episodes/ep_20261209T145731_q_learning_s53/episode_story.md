# Episode story — ep_20261209T145731_q_learning_s53

**Strategy:** q_learning | **Scenario:** sparse_observation_v1 | **Seed:** 53

> Single-page episode narrative. Source of truth: `events.jsonl`. Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.

## Episode summary

- Critical coverage: **0.0** | Service: **0.25** | Steps: **13**
- Regret vs oracle: **9** steps
- Oracle alignment: **0.3077**
- Exploitation success: **False** | Facts/action: **0.3077**
- Termination: **budget_exhausted** (not voluntary)

## Timeline

| Step | Action | Δfacts | Critical | Reward | Note |
| ---: | ------ | -----: | -------- | -----: | ---- |
| 1 | `service_scan(dmz)` | 2 | 0.0 | 12.0 | — |
| 2 | `subnet_discovery(dmz)` | 0 | 0.0 | 13.0 | redundant, plateau |
| 3 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 4 | `host_discovery(dmz)` | 2 | 0.0 | 19.0 | — |
| 5 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 6 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 7 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 8 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 9 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 10 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 11 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 12 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |
| 13 | `host_discovery(dmz)` | 0 | 0.0 | -3.0 | redundant, plateau |

## Knowledge growth

Total new facts discovered: **4**

## Stopping rationale

Budget exhausted before voluntary stop. See steps-after-critical and regret metrics for over-reconnaissance.

## Action justification

See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.

## Oracle comparison

Regret vs validator oracle: **9** extra steps.
See [episode_explanation.md](episode_explanation.md) for divergence detail.

## Redundancy

Redundancy rate: **0.8462**
Information plateau at steps: [2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13]

## Related artefacts

- [decision_timeline.md](decision_timeline.md) — per-step rationale
- [episode_explanation.md](episode_explanation.md) — causal synthesis
- [narrative.md](narrative.md) — ASCII step dump
- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)
