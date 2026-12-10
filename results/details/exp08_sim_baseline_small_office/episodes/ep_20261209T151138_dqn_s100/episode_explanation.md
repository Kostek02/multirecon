# Episode explanation: ep_20261209T151138_dqn_s100

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 7.027
- Step 3: service_scan(user_lan) — 2.213
- Step 4: pivot(files01) — 5.264
- Step 5: service_scan(server_lan) — 1.7628
- Step 6: stop — 3.1576

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **True**
- Oracle alignment score: **1.0**
