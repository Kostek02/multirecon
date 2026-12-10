# Episode explanation: ep_20261209T145733_q_learning_s80

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=0.00, service=0.25, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.25 at stop)

Information plateau steps (zero new facts on scan): [2, 4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: service_scan(dmz) — Q margin=19.5426 runner_up=3.8256
- Step 3: host_discovery(dmz) — Q margin=1.5211 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=0.0 runner_up=0.0
- Step 6: stop — Q margin=0.076 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
