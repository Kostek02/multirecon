# Episode explanation: ep_20261209T150006_dqn_s31

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: service_scan(dmz) — 3.0899
- Step 3: pivot(jump01) — 10.8626
- Step 4: subnet_discovery(internal) — 0.752
- Step 5: host_discovery(internal) — 1.8606
- Step 6: stop — 0.262

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
