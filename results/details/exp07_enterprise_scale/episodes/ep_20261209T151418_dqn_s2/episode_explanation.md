# Episode explanation: ep_20261209T151418_dqn_s2

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 29.3874
- Step 3: service_scan(vpn) — 1.6107
- Step 4: service_scan(mgmt) — 2.1987
- Step 5: pivot(host07) — 18.7696
- Step 6: service_scan(user) — 6.0707
- Step 7: service_scan(server) — 0.0909
- Step 8: host_discovery(server) — 1.9195
- Step 9: subnet_discovery(server) — 0.1407
- Step 10: pivot(host24) — 2.5385
- Step 11: host_discovery(db) — 0.9824
- Step 12: service_scan(mgmt) — 0.8184
- Step 13: service_scan(db) — 0.1958
- Step 14: service_scan(mgmt) — 1.0129
- Step 15: service_scan(db) — 0.1537
- Step 16: service_scan(vpn) — 2.3845
- Step 17: service_scan(vpn) — 1.4047
- Step 18: subnet_discovery(db) — 0.8588

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
