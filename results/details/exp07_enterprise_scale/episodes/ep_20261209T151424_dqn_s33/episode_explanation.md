# Episode explanation: ep_20261209T151424_dqn_s33

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.7117
- Step 3: service_scan(mgmt) — 3.096
- Step 4: service_scan(vpn) — 3.2172
- Step 5: pivot(host07) — 22.09
- Step 6: service_scan(user) — 1.1422
- Step 7: host_discovery(server) — 1.4302
- Step 8: service_scan(server) — 1.6766
- Step 9: pivot(host24) — 10.9878
- Step 10: subnet_discovery(db) — 0.552
- Step 11: subnet_discovery(db) — 1.1908
- Step 12: subnet_discovery(db) — 1.3101
- Step 13: subnet_discovery(db) — 1.3292
- Step 14: subnet_discovery(db) — 1.2232
- Step 15: subnet_discovery(db) — 0.971
- Step 16: subnet_discovery(db) — 0.7122
- Step 17: subnet_discovery(db) — 0.3395
- Step 18: subnet_discovery(db) — 0.0484
- Step 19: subnet_discovery(db) — 0.0059
- Step 20: service_scan(db) — 0.0885

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
