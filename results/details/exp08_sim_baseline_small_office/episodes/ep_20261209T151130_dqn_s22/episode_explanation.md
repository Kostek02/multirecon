# Episode explanation: ep_20261209T151130_dqn_s22

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 0.1314
- Step 3: pivot(jump01) — 5.935
- Step 4: service_scan(user_lan) — 2.1143
- Step 5: service_scan(user_lan) — 2.3633
- Step 6: pivot(files01) — 1.1961
- Step 7: service_scan(server_lan) — 0.1179
- Step 8: service_scan(user_lan) — 1.3193
- Step 9: service_scan(user_lan) — 1.3194
- Step 10: service_scan(user_lan) — 1.3195
- Step 11: stop — 2.7445

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
