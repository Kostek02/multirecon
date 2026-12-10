# Episode explanation: ep_20261209T150523_q_learning_s51

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 12]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=102.9919 runner_up=12.479
- Step 5: service_scan(sink) — Q margin=84.4991 runner_up=9.9825
- Step 6: service_scan(sink) — Q margin=84.4991 runner_up=9.9825
- Step 7: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 8: service_scan(corp) — Q margin=32.8024 runner_up=9.1586
- Step 9: pivot(bridge01) — Q margin=12.1472 runner_up=0.0
- Step 10: host_discovery(ops) — Q margin=6.8622 runner_up=0.919
- Step 11: host_discovery(ops) — Q margin=7.3234 runner_up=0.0
- Step 12: host_discovery(ops) — Q margin=0.2359 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
