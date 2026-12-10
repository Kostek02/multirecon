# Episode explanation: ep_20261209T150244_dqn_s51

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.94 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 1.778
- Step 4: service_scan(ops) — 0.3718
- Step 5: pivot(bastion01) — 3.3397
- Step 6: service_scan(secure) — 0.5012
- Step 7: host_discovery(corp) — 2.75
- Step 8: service_scan(secure) — 1.2932
- Step 9: stop — 2.1102

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
