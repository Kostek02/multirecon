# Episode explanation: ep_20261209T144413_q_learning_s45

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=10.1056 runner_up=75.8791
- Step 2: pivot(jump01) — Q margin=8.8849 runner_up=37.415
- Step 3: host_discovery(internal) — Q margin=2.0 runner_up=12.0
- Step 4: host_discovery(internal) — Q margin=2.0 runner_up=12.0
- Step 5: stop — Q margin=2.9507 runner_up=-2.9507

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
