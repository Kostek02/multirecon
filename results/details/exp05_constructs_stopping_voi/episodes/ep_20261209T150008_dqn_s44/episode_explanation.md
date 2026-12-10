# Episode explanation: ep_20261209T150008_dqn_s44

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: host_discovery(dmz) — 0.3436
- Step 3: pivot(jump01) — 10.3893
- Step 4: service_scan(internal) — 0.1342
- Step 5: service_scan(internal) — 0.2574
- Step 6: subnet_discovery(internal) — 3.4347
- Step 7: stop — 2.0666

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
