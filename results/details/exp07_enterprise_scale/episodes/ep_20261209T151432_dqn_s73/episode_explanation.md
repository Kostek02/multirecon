# Episode explanation: ep_20261209T151432_dqn_s73

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 20.2746
- Step 6: service_scan(user) — 2.679
- Step 7: host_discovery(server) — 1.3373
- Step 8: pivot(host24) — 4.7879
- Step 9: service_scan(mgmt) — 0.456
- Step 10: service_scan(server) — 1.6037
- Step 11: service_scan(db) — 2.4707
- Step 12: subnet_discovery(mgmt) — 0.6995
- Step 13: subnet_discovery(mgmt) — 0.6893
- Step 14: subnet_discovery(mgmt) — 0.5741
- Step 15: subnet_discovery(mgmt) — 0.5633
- Step 16: subnet_discovery(mgmt) — 0.0492
- Step 17: service_scan(db) — 0.2624
- Step 18: service_scan(db) — 0.3075
- Step 19: host_discovery(db) — 0.3275

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
