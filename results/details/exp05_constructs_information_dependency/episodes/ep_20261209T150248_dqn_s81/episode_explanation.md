# Episode explanation: ep_20261209T150248_dqn_s81

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 15 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [6, 7, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 8.0392
- Step 4: pivot(bastion01) — 3.6689
- Step 5: service_scan(secure) — 2.1468
- Step 6: host_discovery(dmz) — 1.4887
- Step 7: host_discovery(dmz) — 0.5468
- Step 8: service_scan(secure) — 1.3648
- Step 9: host_discovery(dmz) — 0.4149
- Step 10: host_discovery(dmz) — 0.5253
- Step 11: host_discovery(dmz) — 0.9611
- Step 12: host_discovery(dmz) — 1.1232
- Step 13: host_discovery(dmz) — 0.4542
- Step 14: host_discovery(corp) — 0.2203
- Step 15: stop — 1.7748

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4**
