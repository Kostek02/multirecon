# Episode explanation: ep_20261209T145729_q_learning_s34

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=0.00, service=0.75, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [1, 6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: service_scan(dmz) — Q margin=19.336 runner_up=4.3165
- Step 3: host_discovery(dmz) — Q margin=1.793 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=1.1377 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=6.3697 runner_up=0.0
- Step 6: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 7: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
