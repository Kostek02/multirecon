# Episode explanation: ep_20261209T151134_dqn_s58

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [2, 7]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 0.1314
- Step 3: host_discovery(dmz) — 0.0626
- Step 4: pivot(jump01) — 5.9904
- Step 5: service_scan(user_lan) — 2.1217
- Step 6: pivot(files01) — 4.5857
- Step 7: service_scan(server_lan) — 1.9182
- Step 8: service_scan(server_lan) — 1.9255
- Step 9: stop — 2.8101

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
