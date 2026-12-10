# Episode explanation: ep_20261209T145734_q_learning_s93

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5, 6, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: service_scan(dmz) — Q margin=18.4699 runner_up=1.6396
- Step 3: pivot(jump01) — Q margin=6.27 runner_up=0.0
- Step 4: host_discovery(internal) — Q margin=0.9 runner_up=0.0
- Step 5: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
