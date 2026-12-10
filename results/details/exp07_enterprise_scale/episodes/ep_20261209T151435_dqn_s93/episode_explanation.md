# Episode explanation: ep_20261209T151435_dqn_s93

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 14, 15, 17]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 36.0066
- Step 3: service_scan(vpn) — 2.3988
- Step 4: service_scan(mgmt) — 0.069
- Step 5: pivot(host07) — 25.5617
- Step 6: service_scan(user) — 4.8689
- Step 7: host_discovery(server) — 1.816
- Step 8: service_scan(server) — 3.9253
- Step 9: pivot(host24) — 10.2521
- Step 10: service_scan(db) — 0.2593
- Step 11: subnet_discovery(mgmt) — 0.3295
- Step 12: service_scan(vpn) — 2.2489
- Step 13: service_scan(vpn) — 2.3806
- Step 14: service_scan(vpn) — 1.8683
- Step 15: service_scan(vpn) — 1.3495
- Step 16: service_scan(db) — 0.3168
- Step 17: service_scan(vpn) — 0.2593

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate mgmt under large enterprise budget.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5882**
