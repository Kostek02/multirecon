# Episode explanation: ep_20261209T151423_dqn_s25

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9, 12, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.7857
- Step 3: service_scan(mgmt) — 0.4549
- Step 4: host_discovery(vpn) — 1.0336
- Step 5: pivot(host07) — 17.0919
- Step 6: service_scan(user) — 3.8356
- Step 7: service_scan(server) — 0.8197
- Step 8: pivot(host24) — 2.0762
- Step 9: host_discovery(mgmt) — 0.1465
- Step 10: service_scan(db) — 0.0907
- Step 11: service_scan(vpn) — 3.1029
- Step 12: service_scan(vpn) — 0.0825
- Step 13: service_scan(vpn) — 0.4298
- Step 14: service_scan(vpn) — 0.7587
- Step 15: service_scan(vpn) — 0.9149
- Step 16: service_scan(vpn) — 0.7389
- Step 17: service_scan(db) — 0.3179
- Step 18: host_discovery(db) — 1.1196

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
