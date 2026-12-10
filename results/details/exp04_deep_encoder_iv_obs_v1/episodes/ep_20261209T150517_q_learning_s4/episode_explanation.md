# Episode explanation: ep_20261209T150517_q_learning_s4

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.55, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 5: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 6: pivot(bridge01) — Q margin=67.8364 runner_up=9.7894
- Step 7: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 8: host_discovery(ops) — Q margin=14.0971 runner_up=0.0
- Step 9: pivot(relay01) — Q margin=35.2989 runner_up=2.28
- Step 10: service_scan(dc) — Q margin=8.7391 runner_up=1.7792
- Step 11: service_scan(dc) — Q margin=8.7391 runner_up=1.7792
- Step 12: subnet_discovery(dc) — Q margin=1.6142 runner_up=0.165

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
