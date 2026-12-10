# Episode explanation: ep_20261209T150000_q_learning_s83

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.80 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=40.8647 runner_up=35.8781
- Step 2: service_scan(dmz) — Q margin=1.5135 runner_up=0.0
- Step 3: pivot(jump01) — Q margin=9.2622 runner_up=0.0
- Step 4: service_scan(internal) — Q margin=3.252 runner_up=0.0
- Step 5: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
