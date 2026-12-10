# Episode explanation: ep_20261209T151124_q_learning_s78

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6, 9, 10, 11, 12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: service_scan(dmz) — Q margin=65.0598 runner_up=1.5211
- Step 3: pivot(jump01) — Q margin=80.7637 runner_up=1.8908
- Step 4: service_scan(user_lan) — Q margin=54.4802 runner_up=3.32
- Step 5: pivot(files01) — Q margin=38.9186 runner_up=0.0
- Step 6: service_scan(server_lan) — Q margin=8.1934 runner_up=0.0
- Step 7: subnet_discovery(server_lan) — Q margin=2.9269 runner_up=0.0
- Step 8: service_scan(server_lan) — Q margin=0.819 runner_up=0.0
- Step 9: service_scan(user_lan) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 11: service_scan(server_lan) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 13: service_scan(server_lan) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 15: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 18: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **12** steps
- Exploitation success: **True**
- Oracle alignment score: **0.3333**
