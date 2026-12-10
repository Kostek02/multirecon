# Episode explanation: ep_20261209T145242_q_learning_s67

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=0.00, service=0.50, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 4, 5, 6, 7, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: service_scan(dmz) — Q margin=37.8316 runner_up=0.0
- Step 3: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
