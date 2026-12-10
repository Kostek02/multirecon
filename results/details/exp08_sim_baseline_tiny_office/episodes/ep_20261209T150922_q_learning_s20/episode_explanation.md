# Episode explanation: ep_20261209T150922_q_learning_s20

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3, 5, 6, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: pivot(jump01) — Q margin=39.1262 runner_up=0.0
- Step 3: subnet_discovery(internal) — Q margin=10.8541 runner_up=2.28
- Step 4: host_discovery(internal) — Q margin=2.0846 runner_up=1.2
- Step 5: service_scan(dmz) — Q margin=1.2 runner_up=0.0
- Step 6: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 7: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(internal) — Q margin=1.4 runner_up=0.0
- Step 11: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 12: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **True**
- Oracle alignment score: **0.3333**
