# Episode explanation: ep_20261209T145245_q_learning_s89

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 4 steps (critical=0.00, service=0.75, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [2]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: service_scan(dmz) — Q margin=37.8316 runner_up=0.0
- Step 3: service_scan(dmz) — Q margin=1.7169 runner_up=0.0
- Step 4: stop — Q margin=2.8725 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **False**
- Oracle alignment score: **1.0**
