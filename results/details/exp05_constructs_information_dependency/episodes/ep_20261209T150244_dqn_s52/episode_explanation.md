# Episode explanation: ep_20261209T150244_dqn_s52

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.3167
- Step 3: service_scan(ops) — 1.274
- Step 4: pivot(bastion01) — 1.8187
- Step 5: host_discovery(dmz) — 0.8933
- Step 6: host_discovery(dmz) — 0.634
- Step 7: host_discovery(secure) — 0.3319
- Step 8: host_discovery(corp) — 1.0351
- Step 9: service_scan(dmz) — 0.997
- Step 10: service_scan(secure) — 3.0143
- Step 11: stop — 2.4364

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
