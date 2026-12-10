# Episode explanation: ep_20261209T150239_dqn_s24

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(ops) — 2.8453
- Step 4: service_scan(dmz) — 1.0242
- Step 5: service_scan(ops) — 0.0919
- Step 6: pivot(bastion01) — 3.2178
- Step 7: service_scan(secure) — 2.1976
- Step 8: service_scan(secure) — 2.3373
- Step 9: service_scan(dmz) — 0.5931
- Step 10: service_scan(secure) — 0.4892
- Step 11: stop — 4.0322

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
