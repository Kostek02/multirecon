# Episode explanation: ep_20261209T151117_q_learning_s27

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: service_scan(dmz) — Q margin=65.0598 runner_up=1.5211
- Step 3: pivot(jump01) — Q margin=80.7637 runner_up=1.8908
- Step 4: service_scan(user_lan) — Q margin=54.4802 runner_up=3.32
- Step 5: service_scan(user_lan) — Q margin=2.6813 runner_up=0.0
- Step 6: host_discovery(user_lan) — Q margin=4.1979 runner_up=0.0135
- Step 7: pivot(files01) — Q margin=22.6238 runner_up=0.0
- Step 8: subnet_discovery(server_lan) — Q margin=4.1372 runner_up=0.0
- Step 9: service_scan(server_lan) — Q margin=0.119 runner_up=0.0
- Step 10: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
