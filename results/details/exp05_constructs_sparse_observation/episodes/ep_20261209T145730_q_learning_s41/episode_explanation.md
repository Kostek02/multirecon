# Episode explanation: ep_20261209T145730_q_learning_s41

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=0.00, service=0.50, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [3, 4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: pivot(jump01) — Q margin=35.3093 runner_up=1.8404
- Step 3: service_scan(internal) — Q margin=4.2668 runner_up=1.0977
- Step 4: host_discovery(dmz) — Q margin=5.1063 runner_up=0.8
- Step 5: stop — Q margin=0.294 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
