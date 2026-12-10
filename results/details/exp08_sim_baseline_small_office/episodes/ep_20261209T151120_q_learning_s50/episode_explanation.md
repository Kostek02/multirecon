# Episode explanation: ep_20261209T151120_q_learning_s50

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=84.8416 runner_up=6.665
- Step 3: service_scan(user_lan) — Q margin=48.4684 runner_up=14.9175
- Step 4: pivot(files01) — Q margin=38.668 runner_up=2.5074
- Step 5: host_discovery(server_lan) — Q margin=7.1966 runner_up=2.168
- Step 6: host_discovery(server_lan) — Q margin=5.2515 runner_up=0.0
- Step 7: service_scan(server_lan) — Q margin=2.28 runner_up=0.0
- Step 8: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
