# Episode explanation: ep_20261209T151428_dqn_s50

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 28.7222
- Step 3: service_scan(vpn) — 0.9756
- Step 4: service_scan(mgmt) — 5.4089
- Step 5: pivot(host07) — 20.0956
- Step 6: service_scan(user) — 6.3444
- Step 7: host_discovery(server) — 1.7314
- Step 8: service_scan(server) — 1.9633
- Step 9: pivot(host24) — 0.1932
- Step 10: subnet_discovery(db) — 0.0379
- Step 11: service_scan(vpn) — 2.3727
- Step 12: service_scan(vpn) — 2.8608
- Step 13: service_scan(vpn) — 2.7959
- Step 14: service_scan(vpn) — 2.8766
- Step 15: service_scan(vpn) — 2.9382
- Step 16: service_scan(vpn) — 2.2203
- Step 17: service_scan(vpn) — 0.6708

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
