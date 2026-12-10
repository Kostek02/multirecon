# Episode explanation: ep_20261209T151434_dqn_s83

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 29.3874
- Step 3: service_scan(vpn) — 1.6107
- Step 4: service_scan(mgmt) — 2.1987
- Step 5: pivot(host07) — 27.0158
- Step 6: service_scan(user) — 5.7297
- Step 7: host_discovery(server) — 1.728
- Step 8: host_discovery(server) — 0.1865
- Step 9: pivot(host24) — 0.5913
- Step 10: service_scan(server) — 2.6012
- Step 11: subnet_discovery(db) — 0.698
- Step 12: service_scan(db) — 1.2909
- Step 13: service_scan(vpn) — 2.3738
- Step 14: service_scan(vpn) — 2.0011
- Step 15: service_scan(vpn) — 1.5381
- Step 16: service_scan(vpn) — 1.4459
- Step 17: service_scan(vpn) — 1.4386
- Step 18: subnet_discovery(vpn) — 0.567

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
