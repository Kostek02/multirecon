# Episode explanation: ep_20261209T150237_dqn_s14

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [8]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(ops) — 2.8453
- Step 4: service_scan(dmz) — 0.5894
- Step 5: pivot(bastion01) — 1.0478
- Step 6: service_scan(secure) — 0.9326
- Step 7: service_scan(ops) — 3.7061
- Step 8: service_scan(secure) — 2.2002
- Step 9: service_scan(secure) — 2.0376
- Step 10: stop — 3.4919

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
