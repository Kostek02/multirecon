# Episode explanation: ep_20261209T151135_dqn_s67

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6, 7, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 1.8626
- Step 3: pivot(jump01) — 7.6057
- Step 4: service_scan(user_lan) — 2.3928
- Step 5: pivot(files01) — 5.5118
- Step 6: service_scan(server_lan) — 0.2539
- Step 7: service_scan(server_lan) — 0.2565
- Step 8: service_scan(server_lan) — 0.2483
- Step 9: service_scan(dmz) — 2.08
- Step 10: service_scan(dmz) — 2.0607
- Step 11: service_scan(dmz) — 0.7425
- Step 12: stop — 3.0581

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
