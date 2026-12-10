# Episode explanation: ep_20261209T150247_dqn_s77

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 5.1981
- Step 4: service_scan(ops) — 2.7165
- Step 5: pivot(bastion01) — 3.7465
- Step 6: service_scan(secure) — 0.7366
- Step 7: stop — 0.84

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: ops_token satisfied; pivot bastion01 unlocks secure subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
