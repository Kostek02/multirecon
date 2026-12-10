# Episode explanation: ep_20261209T151427_dqn_s47

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 1.2648
- Step 5: pivot(host07) — 25.696
- Step 6: service_scan(user) — 6.0236
- Step 7: host_discovery(server) — 0.7121
- Step 8: pivot(host24) — 1.413
- Step 9: service_scan(server) — 7.3125
- Step 10: service_scan(db) — 2.2542
- Step 11: service_scan(vpn) — 1.9629
- Step 12: service_scan(vpn) — 1.9629
- Step 13: service_scan(vpn) — 1.9674
- Step 14: service_scan(vpn) — 1.9648
- Step 15: service_scan(vpn) — 1.7444
- Step 16: service_scan(vpn) — 0.2338
- Step 17: subnet_discovery(db) — 0.6514

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
