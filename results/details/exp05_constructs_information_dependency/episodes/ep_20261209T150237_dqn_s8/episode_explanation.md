# Episode explanation: ep_20261209T150237_dqn_s8

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 11.4578
- Step 3: service_scan(corp) — 3.8382
- Step 4: service_scan(ops) — 4.9845
- Step 5: service_scan(ops) — 3.1655
- Step 6: pivot(bastion01) — 5.3802
- Step 7: service_scan(secure) — 1.5096
- Step 8: service_scan(secure) — 1.8338
- Step 9: stop — 2.6011

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
