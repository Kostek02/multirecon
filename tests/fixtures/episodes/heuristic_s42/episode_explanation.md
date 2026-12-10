# Episode explanation: ep_20260627T154350_heuristic_s42

- **Strategy:** heuristic
- **Scenario:** tiny_office
- **Backend:** offline_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(internal) — R4
- Step 5: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.
