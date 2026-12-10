# Episode explanation: ep_20261209T150239_dqn_s22

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.94 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: host_discovery(corp) — 2.3478
- Step 4: host_discovery(dmz) — 0.2896
- Step 5: service_scan(ops) — 4.431
- Step 6: service_scan(ops) — 1.5794
- Step 7: pivot(bastion01) — 3.1907
- Step 8: service_scan(secure) — 1.4978
- Step 9: service_scan(corp) — 0.8458
- Step 10: service_scan(corp) — 0.5737
- Step 11: stop — 0.9766

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
