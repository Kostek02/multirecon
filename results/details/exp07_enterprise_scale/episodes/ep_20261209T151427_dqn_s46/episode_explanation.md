# Episode explanation: ep_20261209T151427_dqn_s46

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(mgmt) — 2.2338
- Step 5: pivot(host07) — 12.7469
- Step 6: service_scan(user) — 2.093
- Step 7: service_scan(server) — 3.9816
- Step 8: pivot(host24) — 8.0177
- Step 9: service_scan(db) — 3.2628
- Step 10: service_scan(mgmt) — 6.6865
- Step 11: service_scan(mgmt) — 0.8838
- Step 12: service_scan(mgmt) — 0.7433
- Step 13: service_scan(mgmt) — 0.6565
- Step 14: service_scan(mgmt) — 0.5069
- Step 15: service_scan(db) — 0.0472
- Step 16: service_scan(db) — 0.2804

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
