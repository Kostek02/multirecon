# Episode explanation: ep_20261209T150249_dqn_s88

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 14 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [6, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(ops) — 3.7148
- Step 4: pivot(bastion01) — 2.9042
- Step 5: service_scan(secure) — 1.147
- Step 6: service_scan(dmz) — 0.6511
- Step 7: service_scan(dmz) — 0.1379
- Step 8: host_discovery(ops) — 0.5554
- Step 9: host_discovery(ops) — 0.5149
- Step 10: host_discovery(ops) — 0.4727
- Step 11: host_discovery(ops) — 0.0097
- Step 12: service_scan(secure) — 0.8711
- Step 13: host_discovery(corp) — 0.306
- Step 14: stop — 2.6157

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4286**
