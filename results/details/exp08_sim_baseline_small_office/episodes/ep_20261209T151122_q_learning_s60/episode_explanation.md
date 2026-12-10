# Episode explanation: ep_20261209T151122_q_learning_s60

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 32 steps (critical=1.00, service=0.88, reason=budget_exhausted).
Critical asset first reached at step 5.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=84.8416 runner_up=6.665
- Step 3: service_scan(user_lan) — Q margin=48.4684 runner_up=14.9175
- Step 4: pivot(files01) — Q margin=23.9387 runner_up=0.8
- Step 5: host_discovery(server_lan) — Q margin=4.9917 runner_up=0.8
- Step 6: host_discovery(user_lan) — Q margin=2.242 runner_up=0.0
- Step 7: host_discovery(user_lan) — Q margin=1.71 runner_up=0.0
- Step 8: service_scan(server_lan) — Q margin=0.2 runner_up=0.0
- Step 9: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 20: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 21: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 22: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 23: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 24: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 25: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 26: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 27: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 28: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 29: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 30: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 31: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 32: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **26** steps
- Exploitation success: **True**
- Oracle alignment score: **0.1875**
