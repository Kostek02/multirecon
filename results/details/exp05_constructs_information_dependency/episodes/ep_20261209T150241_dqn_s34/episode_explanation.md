# Episode explanation: ep_20261209T150241_dqn_s34

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 0.2041
- Step 3: service_scan(ops) — 1.5206
- Step 4: pivot(bastion01) — 0.3114
- Step 5: host_discovery(dmz) — 0.3926
- Step 6: subnet_discovery(dmz) — 0.2061
- Step 7: service_scan(secure) — 1.1561
- Step 8: service_scan(dmz) — 0.7319
- Step 9: stop — 1.9

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
