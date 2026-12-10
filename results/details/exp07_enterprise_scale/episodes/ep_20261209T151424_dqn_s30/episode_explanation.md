# Episode explanation: ep_20261209T151424_dqn_s30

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
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: pivot(host07) — 5.3288
- Step 5: service_scan(user) — 6.1143
- Step 6: service_scan(mgmt) — 0.3397
- Step 7: service_scan(server) — 0.0478
- Step 8: pivot(host24) — 8.8406
- Step 9: service_scan(vpn) — 1.2391
- Step 10: service_scan(db) — 0.9345
- Step 11: service_scan(db) — 1.068
- Step 12: service_scan(mgmt) — 1.1612
- Step 13: service_scan(user) — 0.2779
- Step 14: service_scan(db) — 0.3168
- Step 15: service_scan(db) — 0.3168
- Step 16: service_scan(db) — 0.3075

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
