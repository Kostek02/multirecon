# Episode explanation: ep_20261209T151428_dqn_s54

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 25.0472
- Step 3: service_scan(vpn) — 2.0511
- Step 4: service_scan(mgmt) — 1.7069
- Step 5: host_discovery(vpn) — 2.5002
- Step 6: pivot(host07) — 21.3275
- Step 7: service_scan(user) — 5.122
- Step 8: service_scan(user) — 4.9756
- Step 9: service_scan(server) — 2.0286
- Step 10: host_discovery(server) — 0.89
- Step 11: pivot(host24) — 6.2185
- Step 12: service_scan(db) — 0.3636
- Step 13: service_scan(mgmt) — 2.6093
- Step 14: service_scan(vpn) — 1.4459
- Step 15: service_scan(mgmt) — 0.4112
- Step 16: service_scan(db) — 0.3168
- Step 17: service_scan(db) — 0.2939
- Step 18: host_discovery(db) — 0.1861

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
