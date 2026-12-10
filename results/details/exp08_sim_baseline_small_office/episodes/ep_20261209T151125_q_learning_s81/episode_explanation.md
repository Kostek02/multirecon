# Episode explanation: ep_20261209T151125_q_learning_s81

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=84.8416 runner_up=6.665
- Step 3: service_scan(user_lan) — Q margin=48.4684 runner_up=14.9175
- Step 4: service_scan(user_lan) — Q margin=16.3407 runner_up=0.0
- Step 5: pivot(files01) — Q margin=38.9186 runner_up=0.0
- Step 6: service_scan(server_lan) — Q margin=8.1934 runner_up=0.0
- Step 7: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
