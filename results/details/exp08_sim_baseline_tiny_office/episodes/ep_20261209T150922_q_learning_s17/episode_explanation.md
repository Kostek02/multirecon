# Episode explanation: ep_20261209T150922_q_learning_s17

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5, 6, 7, 9]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=24.7577 runner_up=7.515
- Step 3: pivot(jump01) — Q margin=36.6211 runner_up=1.2075
- Step 4: host_discovery(internal) — Q margin=10.1418 runner_up=1.2
- Step 5: service_scan(dmz) — Q margin=2.2766 runner_up=0.0
- Step 6: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 8: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.96 runner_up=0.0
- Step 10: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4**
