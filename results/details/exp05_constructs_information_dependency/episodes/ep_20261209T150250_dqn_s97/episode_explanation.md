# Episode explanation: ep_20261209T150250_dqn_s97

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 1.778
- Step 4: pivot(bastion01) — 2.9543
- Step 5: host_discovery(secure) — 0.1688
- Step 6: host_discovery(ops) — 0.4108
- Step 7: service_scan(secure) — 0.2399
- Step 8: host_discovery(corp) — 2.885
- Step 9: service_scan(secure) — 1.2993
- Step 10: stop — 2.0034

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
