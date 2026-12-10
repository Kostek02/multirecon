# Episode explanation: ep_20261209T151433_dqn_s77

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 1.2648
- Step 5: pivot(host07) — 27.0906
- Step 6: service_scan(user) — 5.9012
- Step 7: host_discovery(server) — 1.8726
- Step 8: service_scan(server) — 7.8893
- Step 9: pivot(host24) — 7.0617
- Step 10: service_scan(db) — 2.1894
- Step 11: service_scan(vpn) — 2.3738
- Step 12: subnet_discovery(vpn) — 0.4352
- Step 13: subnet_discovery(vpn) — 0.0596
- Step 14: service_scan(vpn) — 0.3186
- Step 15: service_scan(vpn) — 0.8585
- Step 16: service_scan(db) — 0.36
- Step 17: service_scan(db) — 0.3168
- Step 18: host_discovery(db) — 1.2624

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
