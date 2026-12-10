# Episode explanation: ep_20261209T151117_q_learning_s26

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [5]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=84.8416 runner_up=6.665
- Step 3: service_scan(user_lan) — Q margin=48.4684 runner_up=14.9175
- Step 4: pivot(files01) — Q margin=38.668 runner_up=2.5074
- Step 5: host_discovery(server_lan) — Q margin=7.1966 runner_up=2.168
- Step 6: host_discovery(server_lan) — Q margin=5.2515 runner_up=0.0
- Step 7: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8571**
