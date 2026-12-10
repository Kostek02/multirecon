# Episode explanation: ep_20261209T151433_dqn_s78

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 4.7454
- Step 6: service_scan(user) — 2.6582
- Step 7: service_scan(server) — 3.2263
- Step 8: service_scan(server) — 0.0607
- Step 9: pivot(host24) — 7.3341
- Step 10: service_scan(mgmt) — 4.3463
- Step 11: service_scan(db) — 1.9054
- Step 12: service_scan(vpn) — 0.0034
- Step 13: service_scan(db) — 0.1613
- Step 14: service_scan(db) — 0.2288
- Step 15: service_scan(db) — 0.2823
- Step 16: service_scan(db) — 0.229

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
