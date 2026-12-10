# Episode explanation: ep_20261209T150250_dqn_s94

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [7, 8, 9, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 8.0392
- Step 4: pivot(bastion01) — 3.6689
- Step 5: service_scan(secure) — 2.1468
- Step 6: host_discovery(corp) — 0.1356
- Step 7: host_discovery(dmz) — 0.6651
- Step 8: host_discovery(dmz) — 0.7149
- Step 9: host_discovery(dmz) — 0.8459
- Step 10: host_discovery(dmz) — 0.9916
- Step 11: host_discovery(dmz) — 0.8226
- Step 12: host_discovery(dmz) — 0.5337
- Step 13: stop — 0.4318

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4615**
