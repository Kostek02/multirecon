# Episode explanation: ep_20261209T145730_q_learning_s48

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4, 5]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: service_scan(dmz) — Q margin=18.4699 runner_up=1.6396
- Step 3: pivot(jump01) — Q margin=33.1619 runner_up=0.3849
- Step 4: service_scan(internal) — Q margin=3.8947 runner_up=0.8
- Step 5: host_discovery(internal) — Q margin=4.1733 runner_up=0.0
- Step 6: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 7: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
