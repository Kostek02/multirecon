# Episode explanation: ep_20261209T150003_dqn_s8

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.60 at stop)

Information plateau steps (zero new facts on scan): [3, 6, 8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 2.2723
- Step 3: host_discovery(dmz) — 0.3927
- Step 4: host_discovery(dmz) — 0.3808
- Step 5: host_discovery(internal) — 1.2314
- Step 6: subnet_discovery(internal) — 2.0952
- Step 7: subnet_discovery(internal) — 2.2924
- Step 8: host_discovery(internal) — 0.4867
- Step 9: host_discovery(internal) — 0.3952
- Step 10: host_discovery(internal) — 0.0973
- Step 11: stop — 0.0919

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan reveals critical db01 mysql — mission objective satisfied.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
