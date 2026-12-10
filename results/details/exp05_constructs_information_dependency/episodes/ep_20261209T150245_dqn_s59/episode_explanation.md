# Episode explanation: ep_20261209T150245_dqn_s59

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 9.6503
- Step 3: service_scan(corp) — 3.8382
- Step 4: service_scan(ops) — 2.7839
- Step 5: pivot(bastion01) — 2.5845
- Step 6: service_scan(corp) — 0.1374
- Step 7: service_scan(secure) — 1.5096
- Step 8: stop — 1.729

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
