# Episode explanation: ep_20261209T151424_dqn_s31

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 12, 13, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 9.7659
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 0.3844
- Step 6: pivot(host07) — 30.5759
- Step 7: service_scan(user) — 4.7662
- Step 8: host_discovery(server) — 1.9073
- Step 9: service_scan(server) — 2.1133
- Step 10: pivot(host24) — 12.7906
- Step 11: service_scan(db) — 1.8829
- Step 12: subnet_discovery(mgmt) — 0.2
- Step 13: subnet_discovery(mgmt) — 0.1721
- Step 14: subnet_discovery(mgmt) — 0.095
- Step 15: service_scan(mgmt) — 0.3073
- Step 16: service_scan(db) — 0.2653
- Step 17: service_scan(db) — 0.3171
- Step 18: subnet_discovery(db) — 0.2907

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
