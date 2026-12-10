# Episode explanation: ep_20261209T145956_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=40.8647 runner_up=35.8781
- Step 2: pivot(jump01) — Q margin=36.5591 runner_up=13.4814
- Step 3: service_scan(internal) — Q margin=14.136 runner_up=5.5101
- Step 4: subnet_discovery(internal) — Q margin=14.1947 runner_up=0.0
- Step 5: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Critical asset discovered; continued enumeration has diminishing VoI.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8**
