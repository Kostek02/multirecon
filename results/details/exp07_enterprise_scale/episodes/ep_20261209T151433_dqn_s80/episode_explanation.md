# Episode explanation: ep_20261209T151433_dqn_s80

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 8, 12, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 31.6835
- Step 3: service_scan(vpn) — 1.0303
- Step 4: service_scan(vpn) — 0.0872
- Step 5: service_scan(mgmt) — 1.74
- Step 6: pivot(host07) — 23.1933
- Step 7: service_scan(user) — 4.6364
- Step 8: service_scan(user) — 4.9251
- Step 9: service_scan(user) — 4.7662
- Step 10: host_discovery(server) — 2.2242
- Step 11: pivot(host24) — 1.2131
- Step 12: service_scan(server) — 5.1998
- Step 13: service_scan(server) — 5.6128
- Step 14: subnet_discovery(db) — 0.6281
- Step 15: service_scan(db) — 0.1755
- Step 16: service_scan(vpn) — 2.2735
- Step 17: service_scan(vpn) — 2.6001

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
