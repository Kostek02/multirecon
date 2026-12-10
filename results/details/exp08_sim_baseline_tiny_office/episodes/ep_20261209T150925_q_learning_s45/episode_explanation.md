# Episode explanation: ep_20261209T150925_q_learning_s45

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

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: pivot(jump01) — Q margin=36.258 runner_up=7.9431
- Step 3: subnet_discovery(internal) — Q margin=7.3262 runner_up=4.8146
- Step 4: host_discovery(internal) — Q margin=7.9672 runner_up=4.5264
- Step 5: stop — Q margin=0.1275 runner_up=-0.1275

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
