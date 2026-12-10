# Episode explanation: ep_20261209T150239_dqn_s25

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
- Step 2: service_scan(dmz) — 11.0365
- Step 3: service_scan(dmz) — 10.7359
- Step 4: service_scan(corp) — 4.1962
- Step 5: service_scan(ops) — 4.7467
- Step 6: pivot(bastion01) — 5.3802
- Step 7: service_scan(secure) — 1.5096
- Step 8: stop — 1.729

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
