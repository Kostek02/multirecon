# Episode explanation: ep_20261209T151422_dqn_s22

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: pivot(host07) — 2.1171
- Step 5: service_scan(mgmt) — 0.6331
- Step 6: service_scan(user) — 4.9202
- Step 7: host_discovery(server) — 0.5406
- Step 8: service_scan(server) — 1.8843
- Step 9: pivot(host24) — 8.1267
- Step 10: service_scan(db) — 0.8738
- Step 11: service_scan(mgmt) — 7.4896
- Step 12: service_scan(vpn) — 3.925
- Step 13: service_scan(mgmt) — 1.2497
- Step 14: service_scan(vpn) — 1.1699
- Step 15: service_scan(vpn) — 0.677
- Step 16: service_scan(vpn) — 0.2461
- Step 17: subnet_discovery(db) — 0.3086

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
