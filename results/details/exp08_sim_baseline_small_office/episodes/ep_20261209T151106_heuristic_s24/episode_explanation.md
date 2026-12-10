# Episode explanation: ep_20261209T151106_heuristic_s24

- **Strategy:** heuristic
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 9.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [7, 8, 10]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(user_lan) — R4
- Step 5: pivot(files01) — R2
- Step 6: service_scan(user_lan) — R3
- Step 7: host_discovery(server_lan) — R4
- Step 8: host_discovery(server_lan) — R4
- Step 9: host_discovery(server_lan) — R4
- Step 10: service_scan(server_lan) — R3
- Step 11: service_scan(server_lan) — R3
- Step 12: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
