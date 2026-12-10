# Episode explanation: ep_20261209T150923_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=5.7292 runner_up=1.8
- Step 3: service_scan(dmz) — Q margin=6.2405 runner_up=3.3
- Step 4: pivot(jump01) — Q margin=23.3722 runner_up=1.5094
- Step 5: service_scan(internal) — Q margin=5.5134 runner_up=4.16
- Step 6: stop — Q margin=0.0102 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
