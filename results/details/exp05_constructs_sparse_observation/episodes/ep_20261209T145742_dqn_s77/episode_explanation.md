# Episode explanation: ep_20261209T145742_dqn_s77

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5, 7, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 1.8336
- Step 3: service_scan(dmz) — 0.7387
- Step 4: host_discovery(internal) — 0.8773
- Step 5: host_discovery(internal) — 0.881
- Step 6: host_discovery(internal) — 0.8813
- Step 7: host_discovery(internal) — 0.6563
- Step 8: host_discovery(internal) — 0.6466
- Step 9: host_discovery(internal) — 0.6347
- Step 10: host_discovery(internal) — 0.6289
- Step 11: host_discovery(internal) — 0.6401

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
