# Episode explanation: ep_20261209T151434_dqn_s84

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 20.7857
- Step 3: service_scan(mgmt) — 0.4549
- Step 4: host_discovery(vpn) — 1.0336
- Step 5: pivot(host07) — 16.8614
- Step 6: service_scan(vpn) — 0.2697
- Step 7: service_scan(user) — 5.9344
- Step 8: host_discovery(server) — 1.9585
- Step 9: pivot(host24) — 2.6258
- Step 10: service_scan(server) — 3.8887
- Step 11: service_scan(db) — 0.5021
- Step 12: service_scan(db) — 0.8682
- Step 13: service_scan(vpn) — 1.4323
- Step 14: service_scan(vpn) — 1.5387
- Step 15: service_scan(vpn) — 1.7046
- Step 16: service_scan(vpn) — 1.396
- Step 17: service_scan(vpn) — 0.9797
- Step 18: host_discovery(db) — 0.9055

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Enumerate vpn under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
