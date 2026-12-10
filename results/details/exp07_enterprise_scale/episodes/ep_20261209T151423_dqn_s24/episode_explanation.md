# Episode explanation: ep_20261209T151423_dqn_s24

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2338
- Step 5: pivot(host07) — 27.0952
- Step 6: service_scan(user) — 3.1031
- Step 7: host_discovery(server) — 2.0749
- Step 8: pivot(host24) — 4.2811
- Step 9: service_scan(server) — 5.1601
- Step 10: service_scan(db) — 2.2048
- Step 11: service_scan(mgmt) — 1.1899
- Step 12: subnet_discovery(vpn) — 0.5858
- Step 13: service_scan(vpn) — 0.0196
- Step 14: service_scan(vpn) — 0.5605
- Step 15: service_scan(db) — 0.238
- Step 16: service_scan(db) — 0.3555
- Step 17: service_scan(db) — 0.3168

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
