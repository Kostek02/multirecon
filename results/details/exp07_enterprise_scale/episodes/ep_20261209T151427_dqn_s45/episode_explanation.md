# Episode explanation: ep_20261209T151427_dqn_s45

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 31.2888
- Step 6: service_scan(user) — 4.9739
- Step 7: host_discovery(server) — 1.9763
- Step 8: pivot(host24) — 1.2347
- Step 9: service_scan(server) — 4.758
- Step 10: service_scan(db) — 2.274
- Step 11: subnet_discovery(db) — 0.0363
- Step 12: subnet_discovery(mgmt) — 0.0256
- Step 13: service_scan(db) — 0.3344
- Step 14: service_scan(db) — 0.332
- Step 15: service_scan(db) — 0.3168
- Step 16: service_scan(db) — 0.3075
- Step 17: service_scan(db) — 0.2291
- Step 18: host_discovery(db) — 0.6108

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
