# Episode explanation: ep_20261209T151428_dqn_s51

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 26.9995
- Step 3: service_scan(vpn) — 0.7588
- Step 4: service_scan(mgmt) — 2.8886
- Step 5: pivot(host07) — 17.7549
- Step 6: service_scan(user) — 0.9738
- Step 7: host_discovery(server) — 0.927
- Step 8: service_scan(server) — 2.9802
- Step 9: pivot(host24) — 12.2737
- Step 10: service_scan(db) — 2.2047
- Step 11: service_scan(mgmt) — 5.9912
- Step 12: service_scan(mgmt) — 5.4319
- Step 13: service_scan(vpn) — 1.913
- Step 14: service_scan(vpn) — 1.6218
- Step 15: service_scan(vpn) — 1.3545
- Step 16: service_scan(db) — 0.3175
- Step 17: subnet_discovery(db) — 0.54

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
