# Episode explanation: ep_20261209T151130_dqn_s17

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 3.313
- Step 3: pivot(jump01) — 5.5957
- Step 4: service_scan(user_lan) — 1.8632
- Step 5: service_scan(user_lan) — 2.8239
- Step 6: service_scan(user_lan) — 2.8969
- Step 7: pivot(files01) — 5.2913
- Step 8: service_scan(server_lan) — 1.2462
- Step 9: service_scan(dmz) — 0.2746
- Step 10: stop — 3.0908

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
