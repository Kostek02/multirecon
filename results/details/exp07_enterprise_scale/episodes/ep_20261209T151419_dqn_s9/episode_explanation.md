# Episode explanation: ep_20261209T151419_dqn_s9

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.75, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: service_scan(dmz) — 9.7659
- Step 2: pivot(host02) — 23.262
- Step 3: service_scan(mgmt) — 2.531
- Step 4: service_scan(vpn) — 2.2101
- Step 5: pivot(host07) — 18.8083
- Step 6: service_scan(user) — 6.0417
- Step 7: host_discovery(server) — 1.5686
- Step 8: service_scan(server) — 1.5628
- Step 9: pivot(host24) — 2.146
- Step 10: subnet_discovery(db) — 0.2248
- Step 11: subnet_discovery(db) — 0.0925
- Step 12: service_scan(db) — 0.0051
- Step 13: service_scan(mgmt) — 1.7781
- Step 14: service_scan(mgmt) — 1.9684
- Step 15: service_scan(mgmt) — 2.0866
- Step 16: service_scan(mgmt) — 1.9291
- Step 17: service_scan(mgmt) — 0.5467
- Step 18: host_discovery(db) — 1.0566

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Enumerate server under large enterprise budget.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5556**
