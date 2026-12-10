# Episode explanation: ep_20261209T145729_q_learning_s35

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.25, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.25 at stop)

Information plateau steps (zero new facts on scan): [1, 2]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: service_scan(dmz) — Q margin=19.336 runner_up=4.3165
- Step 3: host_discovery(dmz) — Q margin=5.859 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.9 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=0.9 runner_up=0.0
- Step 6: pivot(jump01) — Q margin=3.4474 runner_up=0.0
- Step 7: service_scan(internal) — Q margin=2.5968 runner_up=0.0
- Step 8: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
