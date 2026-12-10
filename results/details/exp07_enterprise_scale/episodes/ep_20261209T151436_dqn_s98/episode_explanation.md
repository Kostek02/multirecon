# Episode explanation: ep_20261209T151436_dqn_s98

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 13, 14, 15, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 1.2648
- Step 5: pivot(host07) — 27.0906
- Step 6: service_scan(user) — 5.9012
- Step 7: host_discovery(server) — 1.8726
- Step 8: pivot(host24) — 1.4546
- Step 9: service_scan(server) — 5.1861
- Step 10: service_scan(db) — 2.1627
- Step 11: service_scan(db) — 2.0243
- Step 12: service_scan(vpn) — 3.8533
- Step 13: service_scan(vpn) — 0.4705
- Step 14: service_scan(vpn) — 1.1132
- Step 15: service_scan(vpn) — 0.8141
- Step 16: service_scan(db) — 0.3796
- Step 17: subnet_discovery(db) — 0.6898

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
