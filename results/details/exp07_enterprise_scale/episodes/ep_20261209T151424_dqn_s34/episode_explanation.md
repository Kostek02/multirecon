# Episode explanation: ep_20261209T151424_dqn_s34

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 22 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 11, 12, 13, 14, 15, 16, 20, 21, 22]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 18.3258
- Step 3: service_scan(mgmt) — 3.0109
- Step 4: host_discovery(vpn) — 0.8223
- Step 5: pivot(host07) — 16.6072
- Step 6: service_scan(user) — 4.4273
- Step 7: host_discovery(server) — 1.4567
- Step 8: pivot(host24) — 0.3171
- Step 9: service_scan(server) — 7.103
- Step 10: host_discovery(mgmt) — 1.4574
- Step 11: host_discovery(mgmt) — 1.3233
- Step 12: host_discovery(mgmt) — 1.3142
- Step 13: host_discovery(mgmt) — 1.3143
- Step 14: host_discovery(mgmt) — 1.2845
- Step 15: host_discovery(mgmt) — 1.1689
- Step 16: host_discovery(mgmt) — 0.4092
- Step 17: service_scan(db) — 0.3646
- Step 18: service_scan(vpn) — 2.3738
- Step 19: service_scan(vpn) — 0.7369
- Step 20: service_scan(mgmt) — 1.8454
- Step 21: service_scan(mgmt) — 0.9749
- Step 22: service_scan(mgmt) — 0.4909

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **12** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4545**
