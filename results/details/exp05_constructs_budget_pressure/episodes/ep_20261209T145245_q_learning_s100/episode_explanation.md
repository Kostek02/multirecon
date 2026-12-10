# Episode explanation: ep_20261209T145245_q_learning_s100

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 4 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: pivot(jump01) — Q margin=32.7952 runner_up=9.7086
- Step 3: service_scan(internal) — Q margin=9.6187 runner_up=0.9
- Step 4: stop — Q margin=0.4 runner_up=-0.4

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **True**
- Oracle alignment score: **1.0**
