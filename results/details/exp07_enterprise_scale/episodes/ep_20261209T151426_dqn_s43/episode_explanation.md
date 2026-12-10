# Episode explanation: ep_20261209T151426_dqn_s43

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(vpn) — 2.3988
- Step 5: pivot(host07) — 4.7454
- Step 6: service_scan(user) — 2.6582
- Step 7: service_scan(server) — 2.6832
- Step 8: pivot(host24) — 0.3437
- Step 9: service_scan(db) — 0.2949
- Step 10: service_scan(mgmt) — 8.8187
- Step 11: service_scan(vpn) — 1.9751
- Step 12: service_scan(user) — 0.137
- Step 13: service_scan(vpn) — 0.6864
- Step 14: service_scan(vpn) — 1.4927
- Step 15: service_scan(vpn) — 2.2703
- Step 16: service_scan(vpn) — 2.8279

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.625**
