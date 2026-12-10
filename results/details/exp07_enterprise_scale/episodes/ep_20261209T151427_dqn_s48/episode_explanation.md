# Episode explanation: ep_20261209T151427_dqn_s48

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 21 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 15, 16, 17, 18, 21]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 25.0472
- Step 3: service_scan(vpn) — 2.0511
- Step 4: service_scan(mgmt) — 3.3521
- Step 5: host_discovery(vpn) — 0.978
- Step 6: pivot(host07) — 22.2601
- Step 7: service_scan(user) — 5.9344
- Step 8: host_discovery(server) — 2.2648
- Step 9: pivot(host24) — 5.6115
- Step 10: service_scan(server) — 5.6525
- Step 11: subnet_discovery(db) — 0.0181
- Step 12: host_discovery(vpn) — 0.3986
- Step 13: host_discovery(vpn) — 0.152
- Step 14: service_scan(vpn) — 0.1406
- Step 15: subnet_discovery(db) — 0.5112
- Step 16: subnet_discovery(db) — 0.3436
- Step 17: subnet_discovery(db) — 0.0637
- Step 18: subnet_discovery(db) — 0.0036
- Step 19: service_scan(db) — 0.0232
- Step 20: service_scan(db) — 0.2272
- Step 21: host_discovery(db) — 1.053

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **11** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4762**
