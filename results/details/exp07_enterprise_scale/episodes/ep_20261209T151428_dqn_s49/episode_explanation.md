# Episode explanation: ep_20261209T151428_dqn_s49

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 11, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 3.7464
- Step 5: pivot(host07) — 22.9657
- Step 6: service_scan(user) — 5.9012
- Step 7: host_discovery(server) — 0.0114
- Step 8: pivot(host24) — 5.7226
- Step 9: service_scan(server) — 1.4799
- Step 10: host_discovery(mgmt) — 0.0852
- Step 11: host_discovery(mgmt) — 0.2336
- Step 12: service_scan(db) — 0.5701
- Step 13: service_scan(vpn) — 0.7307
- Step 14: service_scan(db) — 2.1843
- Step 15: service_scan(vpn) — 1.6165
- Step 16: service_scan(vpn) — 1.3626
- Step 17: service_scan(vpn) — 0.6691
- Step 18: service_scan(db) — 0.1122

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
