# Episode explanation: ep_20261209T151133_dqn_s44

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 9.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [2, 3]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: host_discovery(dmz) — 3.313
- Step 3: host_discovery(dmz) — 3.3114
- Step 4: host_discovery(dmz) — 3.3097
- Step 5: pivot(jump01) — 5.7256
- Step 6: service_scan(user_lan) — 1.8767
- Step 7: pivot(files01) — 1.7008
- Step 8: host_discovery(user_lan) — 1.8722
- Step 9: service_scan(server_lan) — 1.156
- Step 10: service_scan(dmz) — 1.6642
- Step 11: stop — 2.5035

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
