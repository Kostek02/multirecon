# Episode explanation: ep_20261209T145731_q_learning_s59

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=0.00, service=0.25, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.25 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: subnet_discovery(dmz) — Q margin=5.1944 runner_up=8.2119
- Step 3: pivot(jump01) — Q margin=15.4198 runner_up=1.3957
- Step 4: host_discovery(dmz) — Q margin=3.4697 runner_up=0.0
- Step 5: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
