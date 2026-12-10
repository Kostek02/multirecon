# Episode explanation: ep_20261209T151436_dqn_s96

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9, 10, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 29.3874
- Step 3: service_scan(vpn) — 1.6107
- Step 4: service_scan(mgmt) — 2.1987
- Step 5: pivot(host07) — 20.9119
- Step 6: service_scan(user) — 5.532
- Step 7: host_discovery(server) — 0.2092
- Step 8: service_scan(server) — 1.4022
- Step 9: host_discovery(server) — 1.4463
- Step 10: host_discovery(server) — 1.1686
- Step 11: host_discovery(server) — 0.9373
- Step 12: pivot(host24) — 5.805
- Step 13: subnet_discovery(db) — 1.0775
- Step 14: subnet_discovery(db) — 0.192
- Step 15: service_scan(mgmt) — 2.2926
- Step 16: service_scan(vpn) — 0.664
- Step 17: subnet_discovery(db) — 0.0784
- Step 18: subnet_discovery(db) — 0.0271
- Step 19: service_scan(db) — 0.1531
- Step 20: service_scan(db) — 0.3066

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
