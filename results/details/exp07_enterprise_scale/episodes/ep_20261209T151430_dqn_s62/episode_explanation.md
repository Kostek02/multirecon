# Episode explanation: ep_20261209T151430_dqn_s62

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 5.3065
- Step 3: service_scan(dmz) — 3.7583
- Step 4: pivot(host02) — 40.3557
- Step 5: service_scan(vpn) — 2.3988
- Step 6: service_scan(mgmt) — 4.101
- Step 7: pivot(host07) — 24.6057
- Step 8: service_scan(user) — 5.9012
- Step 9: host_discovery(server) — 1.1693
- Step 10: pivot(host24) — 9.1478
- Step 11: service_scan(server) — 0.2467
- Step 12: service_scan(server) — 0.6556
- Step 13: service_scan(db) — 2.4392
- Step 14: service_scan(db) — 2.2071
- Step 15: service_scan(vpn) — 0.1333
- Step 16: service_scan(db) — 0.3193
- Step 17: subnet_discovery(db) — 0.4546

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
