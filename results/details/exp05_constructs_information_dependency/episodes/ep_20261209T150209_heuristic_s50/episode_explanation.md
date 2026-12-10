# Episode explanation: ep_20261209T150209_heuristic_s50

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 10.

## Stopping

heuristic R1: R1 catalogue complete (service=1.00 at stop)

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: service_scan(dmz) — R3
- Step 3: host_discovery(corp) — R4
- Step 4: service_scan(corp) — R3
- Step 5: service_scan(corp) — R3
- Step 6: host_discovery(ops) — R4
- Step 7: service_scan(ops) — R3
- Step 8: pivot(bastion01) — R2
- Step 9: host_discovery(secure) — R4
- Step 10: service_scan(secure) — R3
- Step 11: stop — R1

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
