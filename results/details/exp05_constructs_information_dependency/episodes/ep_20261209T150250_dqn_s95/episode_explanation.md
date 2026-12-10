# Episode explanation: ep_20261209T150250_dqn_s95

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 1.7713
- Step 3: host_discovery(dmz) — 1.0967
- Step 4: service_scan(ops) — 5.3302
- Step 5: pivot(bastion01) — 3.658
- Step 6: service_scan(ops) — 1.4014
- Step 7: service_scan(secure) — 0.1905
- Step 8: service_scan(dmz) — 2.4589
- Step 9: service_scan(dmz) — 2.2344
- Step 10: stop — 2.9915

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
