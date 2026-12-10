# Episode explanation: ep_20261209T151429_dqn_s59

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 5.4074
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 7.4971
- Step 6: host_discovery(vpn) — 0.1204
- Step 7: pivot(host07) — 25.8983
- Step 8: service_scan(user) — 4.7663
- Step 9: host_discovery(server) — 2.2751
- Step 10: pivot(host24) — 11.8363
- Step 11: service_scan(db) — 4.4143
- Step 12: service_scan(vpn) — 4.4301
- Step 13: service_scan(vpn) — 4.2207
- Step 14: service_scan(vpn) — 4.4321
- Step 15: service_scan(vpn) — 4.2069
- Step 16: service_scan(vpn) — 3.9165
- Step 17: service_scan(vpn) — 3.0822
- Step 18: host_discovery(db) — 0.0654

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
