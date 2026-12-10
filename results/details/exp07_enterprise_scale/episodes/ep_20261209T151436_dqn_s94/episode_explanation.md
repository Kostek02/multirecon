# Episode explanation: ep_20261209T151436_dqn_s94

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 26.9995
- Step 3: service_scan(vpn) — 0.7588
- Step 4: service_scan(mgmt) — 4.3208
- Step 5: host_discovery(vpn) — 0.0913
- Step 6: pivot(host07) — 23.1212
- Step 7: service_scan(user) — 5.2338
- Step 8: host_discovery(server) — 1.8198
- Step 9: host_discovery(server) — 2.6335
- Step 10: pivot(host24) — 4.0339
- Step 11: service_scan(server) — 1.1499
- Step 12: service_scan(db) — 0.0721
- Step 13: subnet_discovery(db) — 0.5777
- Step 14: service_scan(vpn) — 0.5985
- Step 15: service_scan(db) — 0.3831
- Step 16: service_scan(db) — 0.3831
- Step 17: service_scan(db) — 0.3175
- Step 18: service_scan(db) — 0.2936
- Step 19: host_discovery(db) — 1.1971

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
