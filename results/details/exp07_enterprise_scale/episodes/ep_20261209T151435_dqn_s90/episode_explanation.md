# Episode explanation: ep_20261209T151435_dqn_s90

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 31.2888
- Step 6: service_scan(user) — 4.9739
- Step 7: host_discovery(server) — 2.0116
- Step 8: service_scan(server) — 2.1461
- Step 9: pivot(host24) — 3.5342
- Step 10: subnet_discovery(db) — 1.1042
- Step 11: service_scan(db) — 2.7962
- Step 12: service_scan(vpn) — 1.0625
- Step 13: service_scan(vpn) — 1.401
- Step 14: service_scan(vpn) — 1.6771
- Step 15: service_scan(vpn) — 1.6898
- Step 16: service_scan(vpn) — 0.8691
- Step 17: service_scan(db) — 0.3652

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
