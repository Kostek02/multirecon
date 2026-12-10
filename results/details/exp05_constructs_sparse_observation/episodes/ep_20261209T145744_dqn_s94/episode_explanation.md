# Episode explanation: ep_20261209T145744_dqn_s94

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 3.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 7.9677
- Step 3: host_discovery(internal) — 0.8227
- Step 4: host_discovery(internal) — 0.7251
- Step 5: host_discovery(internal) — 0.6058
- Step 6: host_discovery(internal) — 0.6035
- Step 7: host_discovery(internal) — 0.5995
- Step 8: host_discovery(internal) — 0.5936
- Step 9: host_discovery(internal) — 0.5878
- Step 10: host_discovery(internal) — 0.582
- Step 11: host_discovery(internal) — 0.5761
- Step 12: host_discovery(internal) — 0.5703
- Step 13: host_discovery(internal) — 1.002

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3077**
