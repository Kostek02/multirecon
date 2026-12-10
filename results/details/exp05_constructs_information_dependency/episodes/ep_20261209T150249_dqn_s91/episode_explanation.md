# Episode explanation: ep_20261209T150249_dqn_s91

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
- Step 2: service_scan(corp) — 3.3167
- Step 3: service_scan(ops) — 1.4866
- Step 4: service_scan(ops) — 2.1391
- Step 5: pivot(bastion01) — 2.1491
- Step 6: service_scan(dmz) — 0.7265
- Step 7: service_scan(secure) — 1.5096
- Step 8: service_scan(secure) — 0.8887
- Step 9: stop — 2.6011

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
