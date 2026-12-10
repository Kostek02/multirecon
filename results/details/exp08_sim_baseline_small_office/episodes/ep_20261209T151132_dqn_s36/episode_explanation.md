# Episode explanation: ep_20261209T151132_dqn_s36

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 9.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [2, 8]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: service_scan(dmz) — 1.7392
- Step 3: service_scan(dmz) — 1.7306
- Step 4: pivot(jump01) — 7.4884
- Step 5: service_scan(user_lan) — 2.2606
- Step 6: pivot(files01) — 2.23
- Step 7: host_discovery(user_lan) — 0.8103
- Step 8: service_scan(server_lan) — 1.9699
- Step 9: service_scan(server_lan) — 2.007
- Step 10: stop — 2.4899

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
