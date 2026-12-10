# Episode explanation: ep_20261209T151421_dqn_s17

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 23 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13, 15, 16, 17, 18, 19, 22, 23]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: service_scan(dmz) — 3.9915
- Step 3: pivot(host02) — 38.2108
- Step 4: service_scan(vpn) — 2.3988
- Step 5: service_scan(mgmt) — 2.0562
- Step 6: service_scan(vpn) — 1.2844
- Step 7: pivot(host07) — 9.5314
- Step 8: service_scan(user) — 6.3776
- Step 9: host_discovery(server) — 1.369
- Step 10: service_scan(server) — 0.8057
- Step 11: host_discovery(mgmt) — 3.237
- Step 12: host_discovery(mgmt) — 1.5469
- Step 13: host_discovery(mgmt) — 0.7363
- Step 14: pivot(host24) — 0.1947
- Step 15: host_discovery(mgmt) — 0.2335
- Step 16: host_discovery(mgmt) — 0.222
- Step 17: host_discovery(mgmt) — 0.222
- Step 18: host_discovery(mgmt) — 0.2617
- Step 19: host_discovery(mgmt) — 0.2168
- Step 20: subnet_discovery(db) — 0.3098
- Step 21: service_scan(vpn) — 2.5978
- Step 22: service_scan(vpn) — 1.6299
- Step 23: host_discovery(db) — 1.2861

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot host02 to progress toward db subnet.

## Metrics

- Regret vs oracle: **13** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4348**
