# Episode explanation: ep_20261209T151420_dqn_s14

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2338
- Step 5: pivot(host07) — 29.2873
- Step 6: service_scan(user) — 4.7663
- Step 7: host_discovery(server) — 1.8751
- Step 8: pivot(host24) — 1.3286
- Step 9: service_scan(server) — 5.2253
- Step 10: service_scan(db) — 1.7114
- Step 11: subnet_discovery(mgmt) — 0.7722
- Step 12: subnet_discovery(mgmt) — 0.7512
- Step 13: subnet_discovery(mgmt) — 0.6741
- Step 14: subnet_discovery(mgmt) — 0.5694
- Step 15: subnet_discovery(mgmt) — 0.4728
- Step 16: service_scan(db) — 0.2925
- Step 17: service_scan(db) — 0.2918
- Step 18: service_scan(db) — 0.3043
- Step 19: host_discovery(db) — 0.4618

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
