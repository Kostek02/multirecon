# Episode explanation: ep_20261209T150245_dqn_s63

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(ops) — 3.9305
- Step 4: service_scan(dmz) — 1.5967
- Step 5: service_scan(dmz) — 0.7945
- Step 6: pivot(bastion01) — 1.8413
- Step 7: service_scan(secure) — 1.6015
- Step 8: service_scan(secure) — 1.3511
- Step 9: service_scan(ops) — 1.381
- Step 10: stop — 3.4919

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
