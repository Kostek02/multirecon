# Episode explanation: ep_20261209T151423_dqn_s26

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 14, 15, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: pivot(host07) — 5.3288
- Step 5: service_scan(user) — 6.1143
- Step 6: service_scan(mgmt) — 3.7221
- Step 7: service_scan(user) — 1.5223
- Step 8: service_scan(server) — 0.6394
- Step 9: pivot(host24) — 5.2736
- Step 10: service_scan(db) — 2.2542
- Step 11: service_scan(vpn) — 2.3757
- Step 12: subnet_discovery(mgmt) — 0.1178
- Step 13: subnet_discovery(mgmt) — 0.1178
- Step 14: subnet_discovery(mgmt) — 0.0429
- Step 15: subnet_discovery(mgmt) — 0.0046
- Step 16: service_scan(mgmt) — 0.0657
- Step 17: service_scan(db) — 0.3182
- Step 18: host_discovery(db) — 0.7466

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
