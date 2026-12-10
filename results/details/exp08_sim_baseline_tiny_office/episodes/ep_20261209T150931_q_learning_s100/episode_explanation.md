# Episode explanation: ep_20261209T150931_q_learning_s100

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 4 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: pivot(jump01) — Q margin=36.258 runner_up=7.9431
- Step 3: subnet_discovery(internal) — Q margin=7.3262 runner_up=4.8146
- Step 4: stop — Q margin=0.3709 runner_up=-0.3709

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **True**
- Oracle alignment score: **1.0**
