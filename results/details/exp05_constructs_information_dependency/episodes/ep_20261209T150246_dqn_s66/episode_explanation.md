# Episode explanation: ep_20261209T150246_dqn_s66

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 1.778
- Step 4: pivot(bastion01) — 2.9543
- Step 5: host_discovery(secure) — 0.1688
- Step 6: service_scan(secure) — 1.3614
- Step 7: host_discovery(corp) — 3.1438
- Step 8: host_discovery(secure) — 0.4277
- Step 9: host_discovery(secure) — 0.0866
- Step 10: service_scan(secure) — 0.0895
- Step 11: stop — 2.4364

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
