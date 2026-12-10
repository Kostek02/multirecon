# Episode explanation: ep_20261209T150250_dqn_s96

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.94 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 11.4578
- Step 3: service_scan(corp) — 3.8382
- Step 4: service_scan(ops) — 2.7839
- Step 5: host_discovery(corp) — 0.4508
- Step 6: service_scan(ops) — 1.0322
- Step 7: pivot(bastion01) — 1.427
- Step 8: service_scan(secure) — 0.5994
- Step 9: service_scan(ops) — 3.7266
- Step 10: stop — 0.8733

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
