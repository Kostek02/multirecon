# Episode explanation: ep_20261209T151430_dqn_s60

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 26.9995
- Step 3: service_scan(vpn) — 0.7588
- Step 4: service_scan(mgmt) — 2.8886
- Step 5: service_scan(mgmt) — 2.6281
- Step 6: pivot(host07) — 29.3511
- Step 7: service_scan(user) — 5.2144
- Step 8: host_discovery(server) — 2.3173
- Step 9: service_scan(server) — 0.0562
- Step 10: pivot(host24) — 13.0663
- Step 11: service_scan(db) — 0.6268
- Step 12: service_scan(mgmt) — 0.1577
- Step 13: service_scan(mgmt) — 0.7734
- Step 14: service_scan(db) — 0.3013
- Step 15: service_scan(db) — 0.4171
- Step 16: service_scan(db) — 0.385
- Step 17: subnet_discovery(db) — 0.5054

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
