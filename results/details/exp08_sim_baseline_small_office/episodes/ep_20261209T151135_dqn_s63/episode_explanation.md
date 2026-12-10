# Episode explanation: ep_20261209T151135_dqn_s63

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 3.313
- Step 3: pivot(jump01) — 5.5957
- Step 4: service_scan(user_lan) — 1.8632
- Step 5: pivot(files01) — 1.7591
- Step 6: host_discovery(user_lan) — 1.6994
- Step 7: host_discovery(user_lan) — 1.7852
- Step 8: service_scan(server_lan) — 1.168
- Step 9: service_scan(dmz) — 1.66
- Step 10: stop — 2.5288

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
