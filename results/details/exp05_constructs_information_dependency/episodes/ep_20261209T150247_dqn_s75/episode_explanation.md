# Episode explanation: ep_20261209T150247_dqn_s75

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
- Step 4: pivot(bastion01) — 2.632
- Step 5: service_scan(secure) — 1.3308
- Step 6: subnet_discovery(corp) — 1.2436
- Step 7: subnet_discovery(corp) — 1.4958
- Step 8: service_scan(secure) — 1.3499
- Step 9: service_scan(ops) — 2.4326
- Step 10: stop — 3.0923

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
