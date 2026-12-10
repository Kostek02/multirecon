# Episode explanation: ep_20261209T151337_heuristic_s9

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=stop).
Critical asset was **not** discovered.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(host02) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(mgmt) — R4
- Step 5: service_scan(mgmt) — R3
- Step 6: host_discovery(vpn) — R4
- Step 7: pivot(host07) — R2
- Step 8: service_scan(vpn) — R3
- Step 9: host_discovery(server) — R4
- Step 10: pivot(host24) — R2
- Step 11: service_scan(server) — R3
- Step 12: service_scan(server) — R3
- Step 13: service_scan(server) — R3
- Step 14: host_discovery(db) — R4
- Step 15: service_scan(db) — R3
- Step 16: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate dmz under large enterprise budget.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
