# Episode explanation: ep_20261209T151435_dqn_s92

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 28.7222
- Step 3: service_scan(vpn) — 0.9756
- Step 4: service_scan(mgmt) — 4.1861
- Step 5: pivot(host07) — 24.2507
- Step 6: service_scan(user) — 5.8588
- Step 7: host_discovery(server) — 1.6582
- Step 8: service_scan(server) — 8.2874
- Step 9: pivot(host24) — 12.482
- Step 10: service_scan(db) — 2.905
- Step 11: service_scan(vpn) — 2.0156
- Step 12: service_scan(vpn) — 3.2664
- Step 13: service_scan(vpn) — 3.1965
- Step 14: service_scan(vpn) — 2.4938
- Step 15: service_scan(vpn) — 1.0426
- Step 16: service_scan(vpn) — 0.2702
- Step 17: subnet_discovery(db) — 0.4362

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
