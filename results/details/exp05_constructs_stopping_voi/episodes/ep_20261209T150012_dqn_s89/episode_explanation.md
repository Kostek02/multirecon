# Episode explanation: ep_20261209T150012_dqn_s89

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [2, 3, 4]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: host_discovery(dmz) — 0.3436
- Step 3: host_discovery(dmz) — 0.3221
- Step 4: host_discovery(dmz) — 0.2925
- Step 5: host_discovery(dmz) — 0.1924
- Step 6: pivot(jump01) — 12.934
- Step 7: service_scan(internal) — 0.3112
- Step 8: subnet_discovery(internal) — 3.5513
- Step 9: stop — 2.0383

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4444**
