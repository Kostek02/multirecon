# Episode explanation: ep_20261209T150238_dqn_s17

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(ops) — 3.9305
- Step 4: pivot(bastion01) — 2.5676
- Step 5: service_scan(dmz) — 0.0866
- Step 6: service_scan(secure) — 0.2886
- Step 7: service_scan(dmz) — 1.1718
- Step 8: service_scan(ops) — 0.4964
- Step 9: service_scan(secure) — 0.5394
- Step 10: stop — 3.4919

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
