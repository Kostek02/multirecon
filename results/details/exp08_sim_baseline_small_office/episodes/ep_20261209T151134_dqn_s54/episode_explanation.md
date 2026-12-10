# Episode explanation: ep_20261209T151134_dqn_s54

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 5.7676
- Step 3: service_scan(user_lan) — 2.3221
- Step 4: service_scan(user_lan) — 1.2337
- Step 5: pivot(files01) — 3.7399
- Step 6: host_discovery(dmz) — 2.1409
- Step 7: service_scan(server_lan) — 1.1705
- Step 8: service_scan(dmz) — 1.1524
- Step 9: stop — 3.1079

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
