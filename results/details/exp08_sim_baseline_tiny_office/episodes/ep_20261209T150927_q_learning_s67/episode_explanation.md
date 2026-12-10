# Episode explanation: ep_20261209T150927_q_learning_s67

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [2, 6, 7]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=24.7577 runner_up=7.515
- Step 3: host_discovery(dmz) — Q margin=0.6846 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=3.375 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=16.3312 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=7.6811 runner_up=0.5778
- Step 7: subnet_discovery(internal) — Q margin=1.7564 runner_up=1.2
- Step 8: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 9: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4444**
