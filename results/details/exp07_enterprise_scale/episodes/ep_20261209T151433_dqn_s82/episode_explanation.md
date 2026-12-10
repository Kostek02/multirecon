# Episode explanation: ep_20261209T151433_dqn_s82

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2338
- Step 5: pivot(host07) — 29.2873
- Step 6: service_scan(user) — 4.7663
- Step 7: service_scan(user) — 4.7663
- Step 8: host_discovery(server) — 1.7779
- Step 9: service_scan(server) — 0.7112
- Step 10: pivot(host24) — 5.1842
- Step 11: subnet_discovery(db) — 0.4084
- Step 12: service_scan(db) — 1.6393
- Step 13: service_scan(vpn) — 3.3977
- Step 14: service_scan(vpn) — 3.4541
- Step 15: service_scan(vpn) — 3.1204
- Step 16: service_scan(vpn) — 2.815
- Step 17: service_scan(vpn) — 1.7522

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
