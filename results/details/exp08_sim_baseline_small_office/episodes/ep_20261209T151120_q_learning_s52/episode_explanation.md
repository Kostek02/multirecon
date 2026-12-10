# Episode explanation: ep_20261209T151120_q_learning_s52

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
- Step 2: service_scan(dmz) — Q margin=30.0232 runner_up=6.5179
- Step 3: pivot(jump01) — Q margin=80.7637 runner_up=1.8908
- Step 4: service_scan(user_lan) — Q margin=54.4802 runner_up=3.32
- Step 5: pivot(files01) — Q margin=38.9186 runner_up=0.0
- Step 6: service_scan(server_lan) — Q margin=8.1934 runner_up=0.0
- Step 7: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
