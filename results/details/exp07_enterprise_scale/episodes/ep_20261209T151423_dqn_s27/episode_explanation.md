# Episode explanation: ep_20261209T151423_dqn_s27

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: service_scan(dmz) — 3.7583
- Step 4: pivot(host02) — 40.3557
- Step 5: service_scan(vpn) — 2.3988
- Step 6: service_scan(mgmt) — 1.0108
- Step 7: pivot(host07) — 27.4478
- Step 8: service_scan(user) — 3.7036
- Step 9: host_discovery(server) — 2.0619
- Step 10: pivot(host24) — 5.7835
- Step 11: service_scan(db) — 1.2668
- Step 12: service_scan(mgmt) — 0.9179
- Step 13: service_scan(vpn) — 4.4945
- Step 14: service_scan(vpn) — 4.4856
- Step 15: service_scan(vpn) — 4.6159
- Step 16: service_scan(vpn) — 4.6159
- Step 17: subnet_discovery(vpn) — 3.9998

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
