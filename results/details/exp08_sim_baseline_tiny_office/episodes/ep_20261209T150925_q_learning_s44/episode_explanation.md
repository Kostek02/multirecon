# Episode explanation: ep_20261209T150925_q_learning_s44

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=36.1793 runner_up=38.4113
- Step 2: host_discovery(dmz) — Q margin=24.7577 runner_up=7.515
- Step 3: pivot(jump01) — Q margin=36.6211 runner_up=1.2075
- Step 4: host_discovery(internal) — Q margin=10.1418 runner_up=1.2
- Step 5: subnet_discovery(internal) — Q margin=3.523 runner_up=0.0
- Step 6: service_scan(dmz) — Q margin=0.2 runner_up=0.0
- Step 7: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
