# Episode explanation: ep_20261209T145238_q_learning_s22

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [3, 5]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: pivot(jump01) — Q margin=36.8795 runner_up=3.4481
- Step 3: service_scan(dmz) — Q margin=12.8892 runner_up=1.2
- Step 4: service_scan(internal) — Q margin=1.2 runner_up=0.0
- Step 5: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 6: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
