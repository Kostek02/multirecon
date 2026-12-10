# Episode explanation: ep_20261209T151429_dqn_s58

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13, 14, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2604
- Step 5: service_scan(vpn) — 1.0775
- Step 6: pivot(host07) — 30.7701
- Step 7: service_scan(user) — 4.7663
- Step 8: host_discovery(server) — 2.3258
- Step 9: pivot(host24) — 7.0119
- Step 10: service_scan(server) — 2.2576
- Step 11: service_scan(db) — 1.9748
- Step 12: subnet_discovery(db) — 0.6003
- Step 13: service_scan(vpn) — 1.4332
- Step 14: service_scan(vpn) — 1.2577
- Step 15: service_scan(db) — 0.0269
- Step 16: service_scan(db) — 0.2918
- Step 17: service_scan(db) — 0.2782

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
