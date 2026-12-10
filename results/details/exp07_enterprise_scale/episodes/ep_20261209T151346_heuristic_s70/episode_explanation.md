# Episode explanation: ep_20261209T151346_heuristic_s70

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 36 steps (critical=0.25, service=1.00, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(host02) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(mgmt) — R4
- Step 5: service_scan(mgmt) — R3
- Step 6: service_scan(mgmt) — R3
- Step 7: host_discovery(vpn) — R4
- Step 8: service_scan(vpn) — R3
- Step 9: host_discovery(dmz) — R7
- Step 10: host_discovery(dmz) — R7
- Step 11: host_discovery(dmz) — R7
- Step 12: host_discovery(dmz) — R7
- Step 13: host_discovery(dmz) — R7
- Step 14: host_discovery(dmz) — R7
- Step 15: host_discovery(dmz) — R7
- Step 16: host_discovery(dmz) — R7
- Step 17: host_discovery(dmz) — R7
- Step 18: host_discovery(dmz) — R7
- Step 19: host_discovery(dmz) — R7
- Step 20: host_discovery(dmz) — R7
- Step 21: host_discovery(dmz) — R7
- Step 22: host_discovery(dmz) — R7
- Step 23: host_discovery(dmz) — R7
- Step 24: host_discovery(dmz) — R7
- Step 25: host_discovery(dmz) — R7
- Step 26: host_discovery(dmz) — R7
- Step 27: host_discovery(dmz) — R7
- Step 28: host_discovery(dmz) — R7
- Step 29: host_discovery(dmz) — R7
- Step 30: host_discovery(dmz) — R7
- Step 31: host_discovery(dmz) — R7
- Step 32: host_discovery(dmz) — R7
- Step 33: host_discovery(dmz) — R7
- Step 34: host_discovery(dmz) — R7
- Step 35: host_discovery(dmz) — R7
- Step 36: host_discovery(dmz) — R7

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate dmz under large enterprise budget.

## Metrics

- Regret vs oracle: **26** steps
- Exploitation success: **True**
- Oracle alignment score: **0.2778**
