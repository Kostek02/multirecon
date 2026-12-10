# Episode explanation: ep_20261209T150248_dqn_s85

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(corp) — 2.6108
- Step 4: service_scan(ops) — 3.8078
- Step 5: pivot(bastion01) — 3.4216
- Step 6: service_scan(secure) — 0.5244
- Step 7: service_scan(ops) — 3.4623
- Step 8: service_scan(dmz) — 0.0243
- Step 9: service_scan(secure) — 1.9066
- Step 10: stop — 3.4919

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
