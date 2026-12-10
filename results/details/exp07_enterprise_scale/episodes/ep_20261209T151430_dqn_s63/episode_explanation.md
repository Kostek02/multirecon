# Episode explanation: ep_20261209T151430_dqn_s63

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 4.8332
- Step 6: service_scan(user) — 5.5263
- Step 7: service_scan(server) — 3.5757
- Step 8: service_scan(mgmt) — 1.7184
- Step 9: pivot(host24) — 3.3537
- Step 10: host_discovery(vpn) — 1.3118
- Step 11: service_scan(server) — 0.7508
- Step 12: service_scan(db) — 1.4596
- Step 13: service_scan(vpn) — 1.7615
- Step 14: subnet_discovery(mgmt) — 0.7948
- Step 15: service_scan(vpn) — 0.301
- Step 16: service_scan(vpn) — 0.2554
- Step 17: service_scan(db) — 0.3139

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
