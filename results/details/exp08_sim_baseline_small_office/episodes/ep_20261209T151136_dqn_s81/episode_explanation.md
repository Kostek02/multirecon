# Episode explanation: ep_20261209T151136_dqn_s81

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 7.027
- Step 3: service_scan(user_lan) — 2.213
- Step 4: service_scan(user_lan) — 2.7156
- Step 5: pivot(files01) — 5.3206
- Step 6: service_scan(server_lan) — 1.7569
- Step 7: stop — 3.1309

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
