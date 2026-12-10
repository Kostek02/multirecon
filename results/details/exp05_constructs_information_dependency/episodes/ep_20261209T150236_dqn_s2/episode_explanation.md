# Episode explanation: ep_20261209T150236_dqn_s2

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.88 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 11.4578
- Step 3: service_scan(corp) — 3.8382
- Step 4: host_discovery(corp) — 1.085
- Step 5: service_scan(ops) — 4.134
- Step 6: service_scan(ops) — 1.6537
- Step 7: pivot(bastion01) — 5.5668
- Step 8: service_scan(secure) — 2.0047
- Step 9: service_scan(secure) — 1.4895
- Step 10: stop — 0.2702

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
