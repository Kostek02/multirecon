# Episode explanation: ep_20261209T151419_dqn_s8

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 17, 18, 19, 20]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.8641
- Step 3: service_scan(mgmt) — 2.4815
- Step 4: service_scan(vpn) — 0.9665
- Step 5: pivot(host07) — 15.8945
- Step 6: service_scan(user) — 6.132
- Step 7: host_discovery(server) — 2.1062
- Step 8: host_discovery(server) — 0.013
- Step 9: service_scan(server) — 2.8067
- Step 10: pivot(host24) — 3.3259
- Step 11: host_discovery(mgmt) — 0.7311
- Step 12: host_discovery(mgmt) — 0.5906
- Step 13: host_discovery(mgmt) — 0.4519
- Step 14: host_discovery(mgmt) — 0.4314
- Step 15: service_scan(db) — 0.154
- Step 16: service_scan(vpn) — 1.0099
- Step 17: service_scan(vpn) — 0.1143
- Step 18: service_scan(vpn) — 0.6414
- Step 19: service_scan(db) — 0.2982
- Step 20: service_scan(db) — 0.298

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
