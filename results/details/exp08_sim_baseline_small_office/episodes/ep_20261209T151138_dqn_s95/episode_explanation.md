# Episode explanation: ep_20261209T151138_dqn_s95

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 1.8626
- Step 3: pivot(jump01) — 7.6057
- Step 4: service_scan(user_lan) — 2.3928
- Step 5: pivot(files01) — 5.5118
- Step 6: service_scan(server_lan) — 0.2539
- Step 7: service_scan(dmz) — 2.1185
- Step 8: stop — 3.133

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
