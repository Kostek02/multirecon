# Episode explanation: ep_20261209T151434_dqn_s85

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 17, 18, 20]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2338
- Step 5: pivot(host07) — 29.2873
- Step 6: service_scan(user) — 4.7663
- Step 7: host_discovery(server) — 1.3211
- Step 8: service_scan(server) — 0.8002
- Step 9: pivot(host24) — 4.8671
- Step 10: subnet_discovery(db) — 0.1899
- Step 11: service_scan(db) — 1.5286
- Step 12: subnet_discovery(db) — 0.2719
- Step 13: subnet_discovery(db) — 0.5052
- Step 14: subnet_discovery(db) — 0.7099
- Step 15: subnet_discovery(db) — 0.7726
- Step 16: subnet_discovery(db) — 0.5423
- Step 17: subnet_discovery(db) — 0.4262
- Step 18: subnet_discovery(db) — 0.2407
- Step 19: service_scan(db) — 0.1292
- Step 20: host_discovery(db) — 1.0499

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
