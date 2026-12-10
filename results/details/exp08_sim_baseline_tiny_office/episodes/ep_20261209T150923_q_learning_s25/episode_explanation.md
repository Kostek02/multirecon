# Episode explanation: ep_20261209T150923_q_learning_s25

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=29.1321 runner_up=3.8805
- Step 3: pivot(jump01) — Q margin=34.3036 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=5.3791 runner_up=0.77
- Step 5: service_scan(internal) — Q margin=5.5134 runner_up=4.16
- Step 6: stop — Q margin=0.0102 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
