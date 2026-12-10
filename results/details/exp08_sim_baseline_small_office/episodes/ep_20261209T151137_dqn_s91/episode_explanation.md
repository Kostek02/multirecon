# Episode explanation: ep_20261209T151137_dqn_s91

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 5.7676
- Step 3: service_scan(user_lan) — 2.3221
- Step 4: pivot(files01) — 3.684
- Step 5: host_discovery(dmz) — 2.1674
- Step 6: service_scan(server_lan) — 1.1575
- Step 7: service_scan(server_lan) — 1.1705
- Step 8: service_scan(dmz) — 1.1524
- Step 9: service_scan(dmz) — 1.0158
- Step 10: service_scan(dmz) — 0.8791
- Step 11: stop — 3.0742

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
