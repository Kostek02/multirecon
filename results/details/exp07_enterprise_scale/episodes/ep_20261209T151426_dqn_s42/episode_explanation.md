# Episode explanation: ep_20261209T151426_dqn_s42

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 21 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 17, 18, 19, 21]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 26.9995
- Step 3: service_scan(vpn) — 0.7588
- Step 4: service_scan(mgmt) — 2.8886
- Step 5: pivot(host07) — 27.8735
- Step 6: service_scan(user) — 5.3608
- Step 7: host_discovery(server) — 1.8605
- Step 8: host_discovery(server) — 0.5565
- Step 9: pivot(host24) — 0.7321
- Step 10: service_scan(server) — 4.1972
- Step 11: subnet_discovery(db) — 0.698
- Step 12: subnet_discovery(db) — 0.5345
- Step 13: subnet_discovery(db) — 0.4089
- Step 14: subnet_discovery(db) — 0.3725
- Step 15: subnet_discovery(db) — 0.338
- Step 16: subnet_discovery(db) — 0.2071
- Step 17: subnet_discovery(db) — 0.0559
- Step 18: subnet_discovery(db) — 0.0282
- Step 19: subnet_discovery(db) — 0.0018
- Step 20: service_scan(db) — 0.0711
- Step 21: host_discovery(db) — 1.2363

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **11** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4762**
