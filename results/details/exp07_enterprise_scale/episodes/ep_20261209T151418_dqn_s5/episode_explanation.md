# Episode explanation: ep_20261209T151418_dqn_s5

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 22 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 24.9776
- Step 3: service_scan(mgmt) — 1.0415
- Step 4: service_scan(vpn) — 3.236
- Step 5: pivot(host07) — 10.5158
- Step 6: service_scan(user) — 4.7876
- Step 7: host_discovery(server) — 1.05
- Step 8: service_scan(server) — 0.0314
- Step 9: pivot(host24) — 2.8075
- Step 10: host_discovery(mgmt) — 0.7083
- Step 11: host_discovery(mgmt) — 0.8822
- Step 12: host_discovery(mgmt) — 0.2287
- Step 13: service_scan(db) — 0.3906
- Step 14: subnet_discovery(mgmt) — 0.6221
- Step 15: subnet_discovery(mgmt) — 0.6221
- Step 16: subnet_discovery(mgmt) — 0.6221
- Step 17: subnet_discovery(mgmt) — 0.5717
- Step 18: subnet_discovery(mgmt) — 0.6569
- Step 19: subnet_discovery(mgmt) — 0.5455
- Step 20: subnet_discovery(mgmt) — 0.2734
- Step 21: subnet_discovery(mgmt) — 0.0672
- Step 22: host_discovery(mgmt) — 0.352

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **12** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4545**
