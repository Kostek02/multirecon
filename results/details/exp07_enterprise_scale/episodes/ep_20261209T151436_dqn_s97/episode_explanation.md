# Episode explanation: ep_20261209T151436_dqn_s97

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 25.5617
- Step 6: service_scan(user) — 4.8689
- Step 7: host_discovery(server) — 1.7802
- Step 8: pivot(host24) — 3.7856
- Step 9: service_scan(server) — 0.8962
- Step 10: subnet_discovery(db) — 0.698
- Step 11: service_scan(db) — 0.6109
- Step 12: service_scan(mgmt) — 1.5328
- Step 13: service_scan(mgmt) — 1.0233
- Step 14: service_scan(vpn) — 1.7127
- Step 15: service_scan(vpn) — 0.7882
- Step 16: service_scan(db) — 0.3586
- Step 17: service_scan(db) — 0.3168

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
