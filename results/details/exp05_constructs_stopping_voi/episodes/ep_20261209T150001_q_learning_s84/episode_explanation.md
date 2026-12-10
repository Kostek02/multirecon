# Episode explanation: ep_20261209T150001_q_learning_s84

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 7, 8]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=40.8647 runner_up=35.8781
- Step 2: subnet_discovery(dmz) — Q margin=25.8147 runner_up=3.3
- Step 3: pivot(jump01) — Q margin=33.5659 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=5.3963 runner_up=0.0
- Step 5: service_scan(internal) — Q margin=9.6272 runner_up=1.3
- Step 6: host_discovery(internal) — Q margin=0.9 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
