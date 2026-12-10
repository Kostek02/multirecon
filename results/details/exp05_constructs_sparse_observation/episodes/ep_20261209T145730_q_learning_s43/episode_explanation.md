# Episode explanation: ep_20261209T145730_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4, 7]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: pivot(jump01) — Q margin=34.0237 runner_up=2.3735
- Step 3: service_scan(internal) — Q margin=6.71 runner_up=0.649
- Step 4: host_discovery(dmz) — Q margin=5.1394 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=1.729 runner_up=0.0
- Step 6: service_scan(dmz) — Q margin=0.513 runner_up=0.0
- Step 7: host_discovery(internal) — Q margin=0.96 runner_up=0.0
- Step 8: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
