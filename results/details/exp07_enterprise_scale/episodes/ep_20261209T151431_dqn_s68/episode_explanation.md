# Episode explanation: ep_20261209T151431_dqn_s68

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 21 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9, 10, 11, 16, 17, 18, 19, 21]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 25.7437
- Step 3: service_scan(mgmt) — 0.2975
- Step 4: service_scan(vpn) — 2.7595
- Step 5: pivot(host07) — 16.9446
- Step 6: service_scan(user) — 3.8506
- Step 7: host_discovery(server) — 1.1137
- Step 8: host_discovery(server) — 3.4335
- Step 9: host_discovery(server) — 1.3268
- Step 10: host_discovery(server) — 1.0604
- Step 11: host_discovery(server) — 0.3739
- Step 12: pivot(host24) — 0.411
- Step 13: service_scan(server) — 2.178
- Step 14: host_discovery(mgmt) — 0.1515
- Step 15: subnet_discovery(db) — 0.9066
- Step 16: service_scan(vpn) — 0.3044
- Step 17: service_scan(vpn) — 0.5231
- Step 18: service_scan(vpn) — 0.7445
- Step 19: service_scan(vpn) — 0.7042
- Step 20: service_scan(db) — 0.2656
- Step 21: host_discovery(mgmt) — 0.1339

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **11** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4762**
