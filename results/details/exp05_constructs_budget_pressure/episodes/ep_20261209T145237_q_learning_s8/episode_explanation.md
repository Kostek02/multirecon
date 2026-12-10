# Episode explanation: ep_20261209T145237_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: service_scan(dmz) — Q margin=37.803 runner_up=3.3
- Step 3: subnet_discovery(dmz) — Q margin=0.4051 runner_up=1.3106
- Step 4: service_scan(dmz) — Q margin=2.2055 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=6.27 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
