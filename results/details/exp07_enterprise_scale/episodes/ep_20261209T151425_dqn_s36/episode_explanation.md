# Episode explanation: ep_20261209T151425_dqn_s36

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 9.6713
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 4.7454
- Step 6: service_scan(user) — 2.6582
- Step 7: service_scan(server) — 3.413
- Step 8: service_scan(server) — 3.784
- Step 9: pivot(host24) — 4.8974
- Step 10: service_scan(db) — 3.4459
- Step 11: service_scan(mgmt) — 6.4127
- Step 12: service_scan(vpn) — 1.5409
- Step 13: service_scan(vpn) — 1.4388
- Step 14: service_scan(vpn) — 1.392
- Step 15: service_scan(vpn) — 1.1634
- Step 16: service_scan(db) — 0.1512

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
