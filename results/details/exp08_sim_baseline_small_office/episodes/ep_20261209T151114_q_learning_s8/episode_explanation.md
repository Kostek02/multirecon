# Episode explanation: ep_20261209T151114_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: pivot(jump01) — Q margin=43.0333 runner_up=6.4717
- Step 3: service_scan(user_lan) — Q margin=36.079 runner_up=0.8
- Step 4: host_discovery(dmz) — Q margin=12.5901 runner_up=0.0
- Step 5: pivot(files01) — Q margin=19.7734 runner_up=0.0
- Step 6: host_discovery(server_lan) — Q margin=4.2702 runner_up=0.0
- Step 7: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 8: service_scan(dmz) — Q margin=0.2 runner_up=0.0
- Step 9: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Pivot via files01 to unlock server_lan.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
