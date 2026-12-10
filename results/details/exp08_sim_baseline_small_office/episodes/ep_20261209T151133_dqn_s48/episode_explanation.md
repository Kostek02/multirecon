# Episode explanation: ep_20261209T151133_dqn_s48

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 5.7676
- Step 3: service_scan(user_lan) — 2.3221
- Step 4: service_scan(user_lan) — 3.8794
- Step 5: service_scan(user_lan) — 1.3981
- Step 6: pivot(files01) — 3.7957
- Step 7: host_discovery(dmz) — 2.1046
- Step 8: service_scan(server_lan) — 1.1836
- Step 9: service_scan(dmz) — 1.0158
- Step 10: stop — 3.0908

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
