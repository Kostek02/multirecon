# Episode explanation: ep_20261209T150918_heuristic_s74

- **Strategy:** heuristic
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: service_scan(dmz) — R3
- Step 5: service_scan(dmz) — R3
- Step 6: service_scan(dmz) — R3
- Step 7: host_discovery(internal) — R4
- Step 8: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
