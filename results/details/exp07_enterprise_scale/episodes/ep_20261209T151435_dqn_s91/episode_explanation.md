# Episode explanation: ep_20261209T151435_dqn_s91

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 25.0472
- Step 3: service_scan(vpn) — 2.0511
- Step 4: service_scan(mgmt) — 3.11
- Step 5: pivot(host07) — 24.1725
- Step 6: service_scan(user) — 2.1263
- Step 7: service_scan(server) — 0.4195
- Step 8: pivot(host24) — 8.8862
- Step 9: subnet_discovery(db) — 0.9721
- Step 10: service_scan(db) — 3.9941
- Step 11: service_scan(mgmt) — 2.9505
- Step 12: service_scan(mgmt) — 3.2667
- Step 13: service_scan(vpn) — 1.3362
- Step 14: service_scan(vpn) — 1.0778
- Step 15: service_scan(vpn) — 0.7507
- Step 16: service_scan(vpn) — 0.1599
- Step 17: host_discovery(db) — 1.2893

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
