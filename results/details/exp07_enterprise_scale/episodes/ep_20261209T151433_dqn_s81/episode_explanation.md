# Episode explanation: ep_20261209T151433_dqn_s81

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 7.3194
- Step 5: host_discovery(vpn) — 0.3755
- Step 6: pivot(host07) — 14.4887
- Step 7: service_scan(user) — 1.1168
- Step 8: service_scan(server) — 2.4098
- Step 9: pivot(host24) — 6.4865
- Step 10: service_scan(db) — 6.2297
- Step 11: service_scan(mgmt) — 5.724
- Step 12: service_scan(mgmt) — 2.5197
- Step 13: service_scan(vpn) — 1.6376
- Step 14: service_scan(db) — 0.2924
- Step 15: service_scan(vpn) — 0.3292
- Step 16: service_scan(db) — 0.3988
- Step 17: subnet_discovery(db) — 0.3977

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
