# Episode explanation: ep_20261209T150248_dqn_s82

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(ops) — 0.5647
- Step 4: pivot(bastion01) — 1.3703
- Step 5: host_discovery(secure) — 1.1023
- Step 6: subnet_discovery(dmz) — 1.2426
- Step 7: service_scan(secure) — 0.9157
- Step 8: host_discovery(corp) — 1.7083
- Step 9: host_discovery(dmz) — 0.6066
- Step 10: host_discovery(dmz) — 0.3029
- Step 11: service_scan(secure) — 0.3062
- Step 12: stop — 1.0762

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
