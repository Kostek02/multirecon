# Episode explanation: ep_20261209T145738_dqn_s30

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 5, 6, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 1.8336
- Step 3: service_scan(dmz) — 0.7387
- Step 4: service_scan(dmz) — 0.3914
- Step 5: host_discovery(internal) — 0.8529
- Step 6: host_discovery(internal) — 0.8494
- Step 7: host_discovery(internal) — 0.8403
- Step 8: host_discovery(internal) — 0.3104
- Step 9: host_discovery(internal) — 0.3116

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
