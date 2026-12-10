# Episode explanation: ep_20261209T151431_dqn_s71

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 25 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 24.9776
- Step 3: service_scan(mgmt) — 1.0415
- Step 4: service_scan(vpn) — 3.246
- Step 5: pivot(host07) — 25.1425
- Step 6: service_scan(user) — 3.8904
- Step 7: host_discovery(server) — 1.0533
- Step 8: service_scan(server) — 2.5693
- Step 9: pivot(host24) — 2.4317
- Step 10: host_discovery(mgmt) — 1.1622
- Step 11: host_discovery(mgmt) — 1.1641
- Step 12: host_discovery(mgmt) — 1.1641
- Step 13: host_discovery(mgmt) — 1.1641
- Step 14: host_discovery(mgmt) — 1.1641
- Step 15: host_discovery(mgmt) — 1.1641
- Step 16: host_discovery(mgmt) — 1.2189
- Step 17: host_discovery(mgmt) — 1.3326
- Step 18: host_discovery(mgmt) — 1.4025
- Step 19: host_discovery(mgmt) — 0.6903
- Step 20: service_scan(db) — 0.2815
- Step 21: subnet_discovery(mgmt) — 0.2743
- Step 22: subnet_discovery(mgmt) — 0.4333
- Step 23: subnet_discovery(mgmt) — 0.268
- Step 24: subnet_discovery(mgmt) — 0.1552
- Step 25: subnet_discovery(mgmt) — 0.5758

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **15** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4**
