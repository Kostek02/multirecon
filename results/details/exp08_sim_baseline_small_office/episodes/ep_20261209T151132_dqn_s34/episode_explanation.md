# Episode explanation: ep_20261209T151132_dqn_s34

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 25 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 24.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 0.7858
- Step 3: host_discovery(dmz) — 1.1902
- Step 4: service_scan(user_lan) — 2.604
- Step 5: pivot(files01) — 4.9459
- Step 6: host_discovery(dmz) — 0.7108
- Step 7: host_discovery(dmz) — 0.6798
- Step 8: host_discovery(dmz) — 0.6489
- Step 9: host_discovery(dmz) — 0.618
- Step 10: host_discovery(dmz) — 0.587
- Step 11: host_discovery(dmz) — 0.5477
- Step 12: host_discovery(dmz) — 0.5018
- Step 13: host_discovery(dmz) — 0.4559
- Step 14: host_discovery(dmz) — 0.41
- Step 15: host_discovery(dmz) — 0.3641
- Step 16: host_discovery(dmz) — 0.3182
- Step 17: host_discovery(dmz) — 0.2723
- Step 18: host_discovery(dmz) — 0.2281
- Step 19: host_discovery(dmz) — 0.1874
- Step 20: host_discovery(dmz) — 0.1467
- Step 21: host_discovery(dmz) — 0.1027
- Step 22: host_discovery(dmz) — 0.0509
- Step 23: service_scan(dmz) — 0.0138
- Step 24: service_scan(server_lan) — 1.4042
- Step 25: stop — 3.1236

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan user_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **19** steps
- Exploitation success: **True**
- Oracle alignment score: **0.24**
