# Episode explanation: ep_20261209T150243_dqn_s44

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [2]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(corp) — 5.8721
- Step 4: service_scan(ops) — 0.5555
- Step 5: pivot(bastion01) — 3.7501
- Step 6: service_scan(secure) — 0.8584
- Step 7: host_discovery(corp) — 1.3261
- Step 8: host_discovery(dmz) — 1.0667
- Step 9: service_scan(secure) — 0.4258
- Step 10: service_scan(dmz) — 0.5652
- Step 11: stop — 3.5286

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
