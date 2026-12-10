# Episode explanation: ep_20261209T151111_heuristic_s79

- **Strategy:** heuristic
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 11.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [8, 9, 10]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: service_scan(dmz) — R3
- Step 5: host_discovery(user_lan) — R4
- Step 6: pivot(files01) — R2
- Step 7: service_scan(user_lan) — R3
- Step 8: host_discovery(server_lan) — R4
- Step 9: host_discovery(server_lan) — R4
- Step 10: host_discovery(server_lan) — R4
- Step 11: host_discovery(server_lan) — R4
- Step 12: service_scan(server_lan) — R3
- Step 13: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4615**
