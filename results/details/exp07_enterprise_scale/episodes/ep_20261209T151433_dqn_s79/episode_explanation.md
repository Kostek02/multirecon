# Episode explanation: ep_20261209T151433_dqn_s79

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 21.6221
- Step 6: service_scan(user) — 3.0646
- Step 7: service_scan(server) — 1.2601
- Step 8: pivot(host24) — 7.2025
- Step 9: subnet_discovery(db) — 1.1474
- Step 10: service_scan(mgmt) — 0.1312
- Step 11: service_scan(db) — 2.4474
- Step 12: service_scan(vpn) — 0.8123
- Step 13: service_scan(vpn) — 1.002
- Step 14: service_scan(vpn) — 0.1399
- Step 15: service_scan(db) — 0.2633
- Step 16: service_scan(db) — 0.3356
- Step 17: host_discovery(db) — 1.3324

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
