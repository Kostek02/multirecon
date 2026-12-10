# Episode explanation: ep_20261209T151435_dqn_s89

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 4.9673
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 4.7454
- Step 6: service_scan(user) — 2.6582
- Step 7: service_scan(server) — 2.3023
- Step 8: pivot(host24) — 8.1034
- Step 9: service_scan(mgmt) — 3.5593
- Step 10: service_scan(db) — 0.9198
- Step 11: host_discovery(mgmt) — 0.0902
- Step 12: service_scan(vpn) — 1.3155
- Step 13: service_scan(vpn) — 0.9735
- Step 14: service_scan(mgmt) — 0.5988
- Step 15: service_scan(db) — 0.2468
- Step 16: service_scan(db) — 0.2344
- Step 17: subnet_discovery(db) — 0.2981

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
