# Episode explanation: ep_20261209T151430_dqn_s64

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 24.9776
- Step 3: service_scan(mgmt) — 1.0415
- Step 4: service_scan(vpn) — 3.2169
- Step 5: pivot(host07) — 19.4045
- Step 6: service_scan(user) — 2.8185
- Step 7: service_scan(server) — 2.4322
- Step 8: pivot(host24) — 12.109
- Step 9: service_scan(db) — 2.0509
- Step 10: service_scan(mgmt) — 3.1971
- Step 11: service_scan(mgmt) — 3.541
- Step 12: subnet_discovery(vpn) — 0.9577
- Step 13: subnet_discovery(vpn) — 0.5481
- Step 14: service_scan(mgmt) — 0.0869
- Step 15: service_scan(mgmt) — 0.1829
- Step 16: service_scan(db) — 0.4238
- Step 17: subnet_discovery(db) — 0.7865

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
