# Episode explanation: ep_20261209T150250_dqn_s93

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5, 7]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 5.1981
- Step 4: pivot(bastion01) — 0.1767
- Step 5: service_scan(dmz) — 0.4702
- Step 6: service_scan(secure) — 0.9326
- Step 7: service_scan(ops) — 3.0971
- Step 8: service_scan(ops) — 2.7038
- Step 9: service_scan(secure) — 1.9066
- Step 10: stop — 3.4919

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
