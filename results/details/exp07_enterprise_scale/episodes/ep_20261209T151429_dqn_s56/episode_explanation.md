# Episode explanation: ep_20261209T151429_dqn_s56

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 28.7222
- Step 3: service_scan(vpn) — 0.9756
- Step 4: service_scan(mgmt) — 4.1861
- Step 5: pivot(host07) — 24.2507
- Step 6: service_scan(user) — 5.8588
- Step 7: host_discovery(server) — 1.4978
- Step 8: pivot(host24) — 6.1236
- Step 9: service_scan(server) — 4.4519
- Step 10: service_scan(db) — 2.3041
- Step 11: service_scan(vpn) — 1.2016
- Step 12: service_scan(vpn) — 1.4048
- Step 13: service_scan(mgmt) — 0.9993
- Step 14: subnet_discovery(vpn) — 1.3561
- Step 15: subnet_discovery(vpn) — 1.0058
- Step 16: service_scan(db) — 0.3724
- Step 17: service_scan(db) — 0.3168
- Step 18: host_discovery(db) — 0.7162

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
