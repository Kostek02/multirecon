# Episode explanation: ep_20261209T151125_q_learning_s83

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 26 steps (critical=1.00, service=0.88, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=43.0333 runner_up=6.4717
- Step 3: service_scan(user_lan) — Q margin=36.079 runner_up=0.8
- Step 4: host_discovery(dmz) — Q margin=12.5901 runner_up=0.0
- Step 5: pivot(files01) — Q margin=19.7734 runner_up=0.0
- Step 6: host_discovery(server_lan) — Q margin=4.2702 runner_up=0.0
- Step 7: service_scan(dmz) — Q margin=0.542 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 15: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 17: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 19: service_scan(server_lan) — Q margin=0.38 runner_up=0.0
- Step 20: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 21: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 22: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 23: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 24: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 25: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 26: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **20** steps
- Exploitation success: **False**
- Oracle alignment score: **0.2308**
