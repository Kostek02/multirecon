# Episode explanation: ep_20261209T151429_dqn_s55

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 21 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 11, 14, 15, 16, 17, 18, 21]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 29.3874
- Step 3: service_scan(vpn) — 1.6107
- Step 4: service_scan(mgmt) — 3.0269
- Step 5: host_discovery(vpn) — 0.2708
- Step 6: pivot(host07) — 21.4824
- Step 7: service_scan(user) — 5.4865
- Step 8: host_discovery(server) — 2.2827
- Step 9: pivot(host24) — 1.4728
- Step 10: host_discovery(mgmt) — 0.3341
- Step 11: host_discovery(mgmt) — 0.1986
- Step 12: service_scan(server) — 0.0674
- Step 13: host_discovery(db) — 1.751
- Step 14: subnet_discovery(mgmt) — 0.0356
- Step 15: subnet_discovery(vpn) — 0.1783
- Step 16: subnet_discovery(vpn) — 0.3248
- Step 17: subnet_discovery(vpn) — 0.0406
- Step 18: service_scan(vpn) — 0.2831
- Step 19: service_scan(vpn) — 0.1338
- Step 20: service_scan(db) — 0.1532
- Step 21: subnet_discovery(db) — 0.4469

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **11** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4762**
