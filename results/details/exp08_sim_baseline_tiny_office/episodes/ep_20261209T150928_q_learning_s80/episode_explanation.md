# Episode explanation: ep_20261209T150928_q_learning_s80

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: pivot(jump01) — Q margin=39.1262 runner_up=0.0
- Step 3: subnet_discovery(internal) — Q margin=10.8541 runner_up=2.28
- Step 4: service_scan(dmz) — Q margin=7.1105 runner_up=0.0
- Step 5: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
