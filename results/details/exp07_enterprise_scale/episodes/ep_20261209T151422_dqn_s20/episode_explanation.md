# Episode explanation: ep_20261209T151422_dqn_s20

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 23.262
- Step 3: service_scan(mgmt) — 2.531
- Step 4: service_scan(vpn) — 3.217
- Step 5: pivot(host07) — 25.8232
- Step 6: service_scan(user) — 4.2954
- Step 7: service_scan(server) — 0.3855
- Step 8: pivot(host24) — 9.3682
- Step 9: service_scan(db) — 2.1131
- Step 10: service_scan(mgmt) — 4.8666
- Step 11: service_scan(mgmt) — 2.6386
- Step 12: service_scan(mgmt) — 2.7484
- Step 13: service_scan(mgmt) — 2.6042
- Step 14: service_scan(mgmt) — 2.2033
- Step 15: service_scan(mgmt) — 1.4551
- Step 16: service_scan(mgmt) — 1.1006

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
