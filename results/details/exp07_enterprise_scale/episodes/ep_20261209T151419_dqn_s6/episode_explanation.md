# Episode explanation: ep_20261209T151419_dqn_s6

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 31.2888
- Step 6: service_scan(user) — 4.9739
- Step 7: host_discovery(server) — 2.0836
- Step 8: host_discovery(server) — 0.109
- Step 9: pivot(host24) — 4.3496
- Step 10: service_scan(server) — 3.0199
- Step 11: subnet_discovery(db) — 0.0058
- Step 12: service_scan(db) — 0.1177
- Step 13: subnet_discovery(mgmt) — 0.493
- Step 14: subnet_discovery(mgmt) — 0.3514
- Step 15: service_scan(db) — 0.3551
- Step 16: service_scan(db) — 0.3742
- Step 17: service_scan(db) — 0.3168
- Step 18: service_scan(db) — 0.3122
- Step 19: host_discovery(db) — 1.1387

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5263**
