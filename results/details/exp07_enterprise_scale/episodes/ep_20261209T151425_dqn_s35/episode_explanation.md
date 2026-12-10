# Episode explanation: ep_20261209T151425_dqn_s35

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 14, 15, 16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 24.9776
- Step 3: service_scan(mgmt) — 1.0415
- Step 4: service_scan(vpn) — 3.2169
- Step 5: service_scan(vpn) — 0.4265
- Step 6: pivot(host07) — 27.7871
- Step 7: service_scan(user) — 4.7478
- Step 8: host_discovery(server) — 1.5829
- Step 9: service_scan(server) — 1.1668
- Step 10: pivot(host24) — 7.3739
- Step 11: service_scan(db) — 1.1269
- Step 12: service_scan(db) — 1.2654
- Step 13: service_scan(mgmt) — 1.0329
- Step 14: subnet_discovery(mgmt) — 0.3303
- Step 15: subnet_discovery(mgmt) — 0.5515
- Step 16: subnet_discovery(mgmt) — 0.3183
- Step 17: subnet_discovery(mgmt) — 0.064
- Step 18: subnet_discovery(mgmt) — 0.0344
- Step 19: host_discovery(mgmt) — 0.061

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Pivot host07 to progress toward db subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
