# Episode explanation: ep_20261209T145238_q_learning_s23

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: subnet_discovery(dmz) — Q margin=2.9966 runner_up=0.0
- Step 3: service_scan(dmz) — Q margin=4.6832 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: subnet_discovery(dmz) — Q margin=0.3017 runner_up=0.0
- Step 6: pivot(jump01) — Q margin=8.943 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
