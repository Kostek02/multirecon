# Episode explanation: ep_20261209T151431_dqn_s67

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 4.9673
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 2.0562
- Step 6: host_discovery(vpn) — 0.6723
- Step 7: host_discovery(vpn) — 1.3492
- Step 8: pivot(host07) — 24.7468
- Step 9: service_scan(user) — 4.7663
- Step 10: host_discovery(server) — 0.7849
- Step 11: pivot(host24) — 5.2655
- Step 12: host_discovery(db) — 1.4276
- Step 13: service_scan(vpn) — 0.9881
- Step 14: service_scan(db) — 0.4848
- Step 15: service_scan(mgmt) — 4.1889
- Step 16: service_scan(vpn) — 4.4045
- Step 17: service_scan(vpn) — 4.4301
- Step 18: service_scan(vpn) — 4.4853
- Step 19: subnet_discovery(vpn) — 4.288

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
