# Episode explanation: ep_20261209T151134_dqn_s59

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: service_scan(dmz) — 1.6414
- Step 3: pivot(jump01) — 7.2577
- Step 4: service_scan(user_lan) — 2.2368
- Step 5: pivot(files01) — 5.3206
- Step 6: service_scan(server_lan) — 1.7569
- Step 7: service_scan(server_lan) — 1.7511
- Step 8: stop — 3.108

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
