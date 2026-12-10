# Episode explanation: ep_20261209T151421_dqn_s15

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 19.697
- Step 3: service_scan(mgmt) — 0.7334
- Step 4: service_scan(vpn) — 0.9144
- Step 5: host_discovery(vpn) — 1.0336
- Step 6: pivot(host07) — 19.4603
- Step 7: service_scan(user) — 5.9012
- Step 8: service_scan(server) — 2.9961
- Step 9: host_discovery(server) — 0.6399
- Step 10: pivot(host24) — 2.107
- Step 11: subnet_discovery(user) — 0.0592
- Step 12: service_scan(db) — 0.8047
- Step 13: service_scan(vpn) — 3.0943
- Step 14: service_scan(user) — 1.7142
- Step 15: service_scan(db) — 0.4631
- Step 16: service_scan(mgmt) — 2.7105
- Step 17: service_scan(db) — 0.8771
- Step 18: subnet_discovery(db) — 0.6145

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Pivot host07 to progress toward db subnet.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
