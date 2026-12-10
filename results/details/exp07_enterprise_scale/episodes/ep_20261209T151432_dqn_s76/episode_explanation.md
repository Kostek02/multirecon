# Episode explanation: ep_20261209T151432_dqn_s76

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 29.3874
- Step 3: service_scan(vpn) — 1.6107
- Step 4: service_scan(mgmt) — 2.1987
- Step 5: pivot(host07) — 24.5505
- Step 6: service_scan(user) — 3.715
- Step 7: host_discovery(server) — 2.1903
- Step 8: pivot(host24) — 3.0628
- Step 9: service_scan(server) — 1.3753
- Step 10: subnet_discovery(db) — 1.1284
- Step 11: subnet_discovery(db) — 0.7901
- Step 12: subnet_discovery(db) — 1.0584
- Step 13: subnet_discovery(db) — 1.0699
- Step 14: subnet_discovery(db) — 1.1159
- Step 15: subnet_discovery(db) — 1.2883
- Step 16: subnet_discovery(db) — 1.1979
- Step 17: subnet_discovery(db) — 0.8762
- Step 18: subnet_discovery(db) — 0.2824
- Step 19: service_scan(db) — 0.3115
- Step 20: subnet_discovery(db) — 0.3995

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
