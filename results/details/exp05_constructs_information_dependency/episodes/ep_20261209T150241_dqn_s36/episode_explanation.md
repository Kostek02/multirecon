# Episode explanation: ep_20261209T150241_dqn_s36

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [2, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 6.2362
- Step 3: service_scan(dmz) — 5.8531
- Step 4: service_scan(corp) — 4.1962
- Step 5: service_scan(ops) — 3.2216
- Step 6: pivot(bastion01) — 3.7448
- Step 7: service_scan(secure) — 1.0509
- Step 8: host_discovery(corp) — 1.4058
- Step 9: host_discovery(corp) — 0.7169
- Step 10: service_scan(secure) — 0.0474
- Step 11: host_discovery(corp) — 0.9854
- Step 12: stop — 3.7065

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
