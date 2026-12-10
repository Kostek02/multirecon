# Episode explanation: ep_20261209T151431_dqn_s69

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16, 17, 20]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 28.7222
- Step 3: service_scan(vpn) — 0.9756
- Step 4: service_scan(mgmt) — 2.6138
- Step 5: pivot(host07) — 27.8934
- Step 6: service_scan(user) — 4.7663
- Step 7: host_discovery(server) — 2.0396
- Step 8: pivot(host24) — 3.4187
- Step 9: service_scan(server) — 2.9778
- Step 10: subnet_discovery(db) — 0.6282
- Step 11: subnet_discovery(db) — 0.7202
- Step 12: subnet_discovery(db) — 0.8776
- Step 13: subnet_discovery(db) — 0.7719
- Step 14: subnet_discovery(db) — 0.5579
- Step 15: subnet_discovery(db) — 0.278
- Step 16: subnet_discovery(db) — 0.0523
- Step 17: subnet_discovery(db) — 0.0018
- Step 18: service_scan(db) — 0.0616
- Step 19: service_scan(db) — 0.2273
- Step 20: host_discovery(db) — 1.0721

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
