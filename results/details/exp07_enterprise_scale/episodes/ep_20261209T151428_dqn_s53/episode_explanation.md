# Episode explanation: ep_20261209T151428_dqn_s53

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.7857
- Step 3: service_scan(mgmt) — 0.4549
- Step 4: host_discovery(vpn) — 0.4258
- Step 5: pivot(host07) — 16.9296
- Step 6: service_scan(user) — 5.9012
- Step 7: host_discovery(server) — 1.4159
- Step 8: pivot(host24) — 7.2728
- Step 9: service_scan(user) — 2.094
- Step 10: service_scan(db) — 2.463
- Step 11: service_scan(vpn) — 2.9596
- Step 12: service_scan(mgmt) — 3.9287
- Step 13: service_scan(vpn) — 3.0706
- Step 14: service_scan(vpn) — 4.1357
- Step 15: service_scan(vpn) — 4.3254
- Step 16: service_scan(vpn) — 4.2705
- Step 17: service_scan(vpn) — 4.2671
- Step 18: host_discovery(vpn) — 2.0541

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
