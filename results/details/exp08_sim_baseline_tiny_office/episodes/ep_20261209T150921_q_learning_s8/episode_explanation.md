# Episode explanation: ep_20261209T150921_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [2, 6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=29.1321 runner_up=3.8805
- Step 3: pivot(jump01) — Q margin=0.0 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=7.6811 runner_up=0.5778
- Step 7: subnet_discovery(internal) — Q margin=1.7564 runner_up=1.2
- Step 8: stop — Q margin=0.4983 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
