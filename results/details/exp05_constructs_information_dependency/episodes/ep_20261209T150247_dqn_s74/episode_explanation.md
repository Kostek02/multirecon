# Episode explanation: ep_20261209T150247_dqn_s74

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 2.0958
- Step 4: pivot(bastion01) — 1.4969
- Step 5: host_discovery(corp) — 0.0533
- Step 6: service_scan(corp) — 0.0455
- Step 7: service_scan(corp) — 0.255
- Step 8: service_scan(secure) — 2.0814
- Step 9: service_scan(secure) — 0.8369
- Step 10: stop — 2.9915

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
