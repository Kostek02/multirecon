# Episode explanation: ep_20261209T151432_dqn_s74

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
- Step 2: pivot(host02) — 20.7117
- Step 3: service_scan(mgmt) — 3.096
- Step 4: service_scan(vpn) — 2.6667
- Step 5: pivot(host07) — 15.6883
- Step 6: service_scan(user) — 5.0899
- Step 7: service_scan(user) — 0.8243
- Step 8: service_scan(server) — 0.1146
- Step 9: pivot(host24) — 4.4462
- Step 10: subnet_discovery(db) — 0.9934
- Step 11: service_scan(db) — 0.8969
- Step 12: service_scan(mgmt) — 4.7965
- Step 13: service_scan(mgmt) — 1.9946
- Step 14: service_scan(mgmt) — 2.1163
- Step 15: service_scan(mgmt) — 2.2346
- Step 16: service_scan(mgmt) — 1.5225
- Step 17: host_discovery(db) — 0.3282

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
