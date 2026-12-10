# Episode explanation: ep_20261209T151427_dqn_s44

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 14, 15, 16, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 0.3844
- Step 6: pivot(host07) — 24.308
- Step 7: service_scan(user) — 5.9348
- Step 8: host_discovery(server) — 1.8491
- Step 9: pivot(host24) — 1.4939
- Step 10: service_scan(server) — 2.6529
- Step 11: subnet_discovery(db) — 1.0776
- Step 12: subnet_discovery(db) — 0.0651
- Step 13: subnet_discovery(mgmt) — 0.0068
- Step 14: subnet_discovery(db) — 0.3713
- Step 15: subnet_discovery(db) — 0.3376
- Step 16: subnet_discovery(db) — 0.0956
- Step 17: service_scan(db) — 0.0694
- Step 18: service_scan(db) — 0.2918
- Step 19: subnet_discovery(db) — 0.6361

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
