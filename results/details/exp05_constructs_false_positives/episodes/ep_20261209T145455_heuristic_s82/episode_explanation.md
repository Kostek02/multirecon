# Episode explanation: ep_20261209T145455_heuristic_s82

- **Strategy:** heuristic
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 4.

## Stopping

heuristic R1: R1 catalogue complete (service=0.60 at stop)

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(internal) — R4
- Step 5: service_scan(internal) — R3
- Step 6: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
