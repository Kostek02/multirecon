# Episode explanation: ep_20261209T151437_dqn_s100

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 3.818
- Step 5: pivot(host07) — 19.5678
- Step 6: service_scan(user) — 6.0927
- Step 7: service_scan(server) — 0.6917
- Step 8: pivot(host24) — 1.6112
- Step 9: service_scan(user) — 2.2538
- Step 10: service_scan(db) — 2.2542
- Step 11: service_scan(vpn) — 2.1117
- Step 12: service_scan(vpn) — 2.548
- Step 13: subnet_discovery(vpn) — 0.1695
- Step 14: subnet_discovery(vpn) — 0.2274
- Step 15: service_scan(db) — 0.1898
- Step 16: service_scan(db) — 0.3229
- Step 17: subnet_discovery(db) — 1.0125

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
