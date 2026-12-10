# Episode explanation: ep_20261209T150522_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.65, reason=budget_exhausted).
Critical asset first reached at step 13.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=102.9919 runner_up=12.479
- Step 5: service_scan(sink) — Q margin=84.4991 runner_up=9.9825
- Step 6: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 7: pivot(bridge01) — Q margin=67.8364 runner_up=9.7894
- Step 8: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 9: service_scan(ops) — Q margin=23.1869 runner_up=3.0951
- Step 10: host_discovery(ops) — Q margin=8.9288 runner_up=0.0
- Step 11: host_discovery(ops) — Q margin=8.9288 runner_up=0.0
- Step 12: pivot(relay01) — Q margin=26.8026 runner_up=0.0
- Step 13: host_discovery(dc) — Q margin=6.05 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6154**
