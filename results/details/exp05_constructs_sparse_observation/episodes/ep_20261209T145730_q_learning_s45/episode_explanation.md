# Episode explanation: ep_20261209T145730_q_learning_s45

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: pivot(jump01) — Q margin=35.6311 runner_up=0.0
- Step 3: service_scan(internal) — Q margin=3.1875 runner_up=1.52
- Step 4: service_scan(internal) — Q margin=3.8947 runner_up=0.8
- Step 5: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
