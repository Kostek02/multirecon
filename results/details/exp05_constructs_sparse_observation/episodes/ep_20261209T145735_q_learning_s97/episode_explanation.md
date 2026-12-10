# Episode explanation: ep_20261209T145735_q_learning_s97

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 7, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: subnet_discovery(dmz) — Q margin=11.1946 runner_up=3.3
- Step 3: pivot(jump01) — Q margin=24.923 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=8.84 runner_up=0.8
- Step 5: host_discovery(dmz) — Q margin=2.6815 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=1.3252 runner_up=0.0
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
