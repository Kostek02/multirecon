# Episode explanation: ep_20261209T150012_dqn_s83

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.60 at stop)

Information plateau steps (zero new facts on scan): [6, 7, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 3.7984
- Step 3: host_discovery(dmz) — 0.4431
- Step 4: host_discovery(internal) — 1.1496
- Step 5: subnet_discovery(internal) — 2.044
- Step 6: host_discovery(internal) — 0.7265
- Step 7: host_discovery(internal) — 0.6573
- Step 8: host_discovery(internal) — 0.4912
- Step 9: host_discovery(internal) — 0.1321
- Step 10: stop — 0.115

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan reveals critical db01 mysql — mission objective satisfied.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
