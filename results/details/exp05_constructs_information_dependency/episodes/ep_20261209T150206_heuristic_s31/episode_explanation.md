# Episode explanation: ep_20261209T150206_heuristic_s31

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.81, reason=stop).
Critical asset first reached at step 10.

## Stopping

heuristic R1: R1 catalogue complete (service=0.81 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: host_discovery(dmz) — R4
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(corp) — R4
- Step 5: service_scan(corp) — R3
- Step 6: service_scan(corp) — R3
- Step 7: host_discovery(ops) — R4
- Step 8: service_scan(ops) — R3
- Step 9: pivot(bastion01) — R2
- Step 10: host_discovery(secure) — R4
- Step 11: service_scan(secure) — R3
- Step 12: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
