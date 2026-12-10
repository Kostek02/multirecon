# Episode explanation: ep_20261209T144416_q_learning_s71

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 38 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 37.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=10.1056 runner_up=75.8791
- Step 2: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 3: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 20: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 21: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 22: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 23: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 24: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 25: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 26: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 27: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 28: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 29: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 30: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 31: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 32: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 33: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 34: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 35: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 36: pivot(jump01) — Q margin=8.8849 runner_up=37.415
- Step 37: host_discovery(internal) — Q margin=2.0 runner_up=12.0
- Step 38: stop — Q margin=2.9507 runner_up=-2.9507

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **34** steps
- Exploitation success: **True**
- Oracle alignment score: **0.1053**
