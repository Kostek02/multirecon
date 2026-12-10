# Episode explanation: ep_20261209T151137_dqn_s90

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 7.027
- Step 3: service_scan(user_lan) — 2.213
- Step 4: pivot(files01) — 1.7175
- Step 5: service_scan(server_lan) — 0.1339
- Step 6: service_scan(user_lan) — 1.3153
- Step 7: stop — 3.1309

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
