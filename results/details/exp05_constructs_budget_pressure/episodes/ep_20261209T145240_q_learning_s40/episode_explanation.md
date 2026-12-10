# Episode explanation: ep_20261209T145240_q_learning_s40

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: service_scan(dmz) — Q margin=37.803 runner_up=3.3
- Step 3: pivot(jump01) — Q margin=37.8386 runner_up=3.1427
- Step 4: host_discovery(internal) — Q margin=6.2906 runner_up=3.252
- Step 5: service_scan(internal) — Q margin=6.9768 runner_up=0.8
- Step 6: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
