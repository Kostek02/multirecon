# Episode explanation: ep_20261209T151436_dqn_s99

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 11, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 7.3194
- Step 5: host_discovery(vpn) — 0.5488
- Step 6: host_discovery(vpn) — 0.2562
- Step 7: pivot(host07) — 26.8446
- Step 8: service_scan(user) — 4.7815
- Step 9: host_discovery(server) — 1.7238
- Step 10: pivot(host24) — 7.4797
- Step 11: service_scan(user) — 1.3223
- Step 12: service_scan(user) — 0.9134
- Step 13: service_scan(server) — 0.9289
- Step 14: service_scan(db) — 2.2071
- Step 15: service_scan(vpn) — 1.4953
- Step 16: service_scan(db) — 0.3168
- Step 17: service_scan(db) — 0.3075
- Step 18: service_scan(db) — 0.2273

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
