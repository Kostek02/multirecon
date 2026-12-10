# Episode explanation: ep_20261209T151434_dqn_s88

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 5.5869
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 0.7529
- Step 6: service_scan(user) — 4.8053
- Step 7: service_scan(mgmt) — 0.4765
- Step 8: service_scan(server) — 2.8114
- Step 9: service_scan(server) — 0.8496
- Step 10: pivot(host24) — 13.146
- Step 11: service_scan(user) — 0.5697
- Step 12: service_scan(db) — 2.2575
- Step 13: service_scan(vpn) — 1.4809
- Step 14: service_scan(db) — 0.2537
- Step 15: service_scan(db) — 0.2941
- Step 16: service_scan(db) — 0.3175

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
