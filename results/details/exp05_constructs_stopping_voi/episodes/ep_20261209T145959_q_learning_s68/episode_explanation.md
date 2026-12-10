# Episode explanation: ep_20261209T145959_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.40, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 6, 7, 8, 9, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=40.8647 runner_up=35.8781
- Step 2: host_discovery(dmz) — Q margin=3.7433 runner_up=0.0
- Step 3: pivot(jump01) — Q margin=6.2312 runner_up=0.0388
- Step 4: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 5: subnet_discovery(internal) — Q margin=4.738 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
