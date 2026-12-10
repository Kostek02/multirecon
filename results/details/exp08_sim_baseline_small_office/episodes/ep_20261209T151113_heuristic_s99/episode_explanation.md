# Episode explanation: ep_20261209T151113_heuristic_s99

- **Strategy:** heuristic
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 24 steps (critical=1.00, service=0.88, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 9, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: service_scan(dmz) — R3
- Step 5: host_discovery(user_lan) — R4
- Step 6: pivot(files01) — R2
- Step 7: service_scan(user_lan) — R3
- Step 8: service_scan(user_lan) — R3
- Step 9: service_scan(user_lan) — R3
- Step 10: service_scan(user_lan) — R3
- Step 11: host_discovery(server_lan) — R4
- Step 12: service_scan(server_lan) — R3
- Step 13: host_discovery(server_lan) — R6
- Step 14: host_discovery(server_lan) — R6
- Step 15: host_discovery(server_lan) — R6
- Step 16: host_discovery(server_lan) — R6
- Step 17: host_discovery(server_lan) — R6
- Step 18: host_discovery(server_lan) — R6
- Step 19: host_discovery(server_lan) — R6
- Step 20: host_discovery(server_lan) — R6
- Step 21: host_discovery(server_lan) — R6
- Step 22: host_discovery(server_lan) — R6
- Step 23: host_discovery(server_lan) — R6
- Step 24: host_discovery(server_lan) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **18** steps
- Exploitation success: **False**
- Oracle alignment score: **0.25**
