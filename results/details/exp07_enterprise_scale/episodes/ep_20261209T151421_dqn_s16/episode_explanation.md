# Episode explanation: ep_20261209T151421_dqn_s16

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 13, 14, 15, 16, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 0.3844
- Step 6: pivot(host07) — 24.308
- Step 7: service_scan(user) — 5.9348
- Step 8: host_discovery(server) — 1.8491
- Step 9: pivot(host24) — 1.4906
- Step 10: service_scan(server) — 3.3467
- Step 11: subnet_discovery(db) — 1.0775
- Step 12: service_scan(mgmt) — 0.0837
- Step 13: subnet_discovery(db) — 0.4642
- Step 14: subnet_discovery(db) — 0.2746
- Step 15: subnet_discovery(db) — 0.1017
- Step 16: subnet_discovery(db) — 0.0092
- Step 17: service_scan(db) — 0.0087
- Step 18: service_scan(db) — 0.3175
- Step 19: host_discovery(db) — 1.264

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
