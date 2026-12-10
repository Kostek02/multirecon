# Episode explanation: ep_20261209T151420_dqn_s12

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.50, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 31.6904
- Step 6: service_scan(user) — 5.063
- Step 7: host_discovery(server) — 2.3667
- Step 8: pivot(host24) — 4.0868
- Step 9: service_scan(server) — 3.2328
- Step 10: subnet_discovery(db) — 0.6621
- Step 11: service_scan(vpn) — 3.5933
- Step 12: service_scan(vpn) — 2.5712
- Step 13: service_scan(vpn) — 2.0306
- Step 14: service_scan(vpn) — 1.8067
- Step 15: service_scan(vpn) — 1.3865
- Step 16: service_scan(vpn) — 0.5536
- Step 17: service_scan(vpn) — 0.046

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
