# Episode explanation: ep_20261209T151429_dqn_s57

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
- Step 2: pivot(host02) — 19.697
- Step 3: service_scan(mgmt) — 0.7334
- Step 4: host_discovery(vpn) — 1.0336
- Step 5: pivot(host07) — 18.0981
- Step 6: service_scan(user) — 4.6897
- Step 7: host_discovery(server) — 1.0631
- Step 8: service_scan(server) — 5.5123
- Step 9: pivot(host24) — 4.2877
- Step 10: service_scan(db) — 1.0679
- Step 11: service_scan(vpn) — 1.553
- Step 12: service_scan(mgmt) — 3.9726
- Step 13: service_scan(mgmt) — 3.3429
- Step 14: service_scan(mgmt) — 1.9199
- Step 15: service_scan(mgmt) — 0.9163
- Step 16: service_scan(db) — 0.4922
- Step 17: service_scan(db) — 0.9417
- Step 18: host_discovery(db) — 1.0932

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
