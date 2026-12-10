# Episode explanation: ep_20261209T151420_dqn_s11

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 0.3844
- Step 6: pivot(host07) — 32.521
- Step 7: service_scan(user) — 4.8275
- Step 8: host_discovery(server) — 2.2751
- Step 9: pivot(host24) — 5.1538
- Step 10: service_scan(server) — 6.5354
- Step 11: service_scan(server) — 7.102
- Step 12: subnet_discovery(db) — 0.615
- Step 13: service_scan(db) — 0.3884
- Step 14: service_scan(vpn) — 1.3666
- Step 15: service_scan(vpn) — 0.3296
- Step 16: service_scan(db) — 0.0049
- Step 17: service_scan(db) — 0.2291

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
