# Episode explanation: ep_20261209T151129_dqn_s3

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 7.027
- Step 3: service_scan(user_lan) — 2.213
- Step 4: service_scan(user_lan) — 2.2368
- Step 5: service_scan(user_lan) — 2.7813
- Step 6: pivot(files01) — 5.3772
- Step 7: service_scan(server_lan) — 1.7511
- Step 8: stop — 3.108

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
