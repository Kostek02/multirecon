# Episode explanation: ep_20261209T151431_dqn_s70

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 25.0472
- Step 3: service_scan(vpn) — 2.0511
- Step 4: service_scan(mgmt) — 3.11
- Step 5: pivot(host07) — 27.2959
- Step 6: service_scan(user) — 5.9344
- Step 7: host_discovery(server) — 1.8333
- Step 8: pivot(host24) — 5.2231
- Step 9: service_scan(server) — 1.0776
- Step 10: subnet_discovery(db) — 0.3393
- Step 11: service_scan(db) — 2.7852
- Step 12: service_scan(vpn) — 2.0442
- Step 13: service_scan(vpn) — 2.2241
- Step 14: service_scan(vpn) — 1.8848
- Step 15: service_scan(vpn) — 0.65
- Step 16: service_scan(db) — 0.2778
- Step 17: service_scan(db) — 0.2291

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
