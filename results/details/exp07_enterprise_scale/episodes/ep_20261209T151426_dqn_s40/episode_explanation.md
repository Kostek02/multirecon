# Episode explanation: ep_20261209T151426_dqn_s40

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13, 14, 15, 16, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.7857
- Step 3: service_scan(mgmt) — 0.4549
- Step 4: host_discovery(vpn) — 0.4258
- Step 5: host_discovery(vpn) — 1.484
- Step 6: pivot(host07) — 17.5834
- Step 7: service_scan(user) — 5.9012
- Step 8: host_discovery(server) — 0.9222
- Step 9: pivot(host24) — 12.5721
- Step 10: service_scan(db) — 2.0663
- Step 11: service_scan(vpn) — 1.4718
- Step 12: subnet_discovery(db) — 0.2912
- Step 13: service_scan(vpn) — 1.2131
- Step 14: service_scan(vpn) — 1.2045
- Step 15: service_scan(vpn) — 1.369
- Step 16: service_scan(vpn) — 0.8019
- Step 17: service_scan(mgmt) — 0.0171
- Step 18: service_scan(vpn) — 3.2556
- Step 19: host_discovery(db) — 1.1742

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
