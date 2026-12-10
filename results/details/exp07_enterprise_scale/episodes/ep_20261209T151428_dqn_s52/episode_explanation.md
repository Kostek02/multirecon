# Episode explanation: ep_20261209T151428_dqn_s52

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 19.697
- Step 3: service_scan(mgmt) — 0.7334
- Step 4: host_discovery(vpn) — 1.0336
- Step 5: host_discovery(vpn) — 1.0336
- Step 6: pivot(host07) — 18.1771
- Step 7: service_scan(user) — 5.0506
- Step 8: service_scan(server) — 4.2521
- Step 9: pivot(host24) — 2.3234
- Step 10: service_scan(user) — 1.864
- Step 11: service_scan(db) — 2.3234
- Step 12: service_scan(vpn) — 0.6167
- Step 13: subnet_discovery(db) — 0.1908
- Step 14: service_scan(db) — 0.7165
- Step 15: service_scan(db) — 0.7566
- Step 16: service_scan(db) — 0.5958
- Step 17: service_scan(db) — 0.4793
- Step 18: subnet_discovery(db) — 0.4362

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
