# Episode explanation: ep_20261209T150525_q_learning_s73

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 17 steps (critical=0.00, service=0.70, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 5: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 6: service_scan(corp) — Q margin=11.49 runner_up=0.0
- Step 7: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 8: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 9: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 10: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 11: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 12: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 13: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 14: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 15: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 16: host_discovery(sink) — Q margin=5.1706 runner_up=0.0
- Step 17: host_discovery(sink) — Q margin=5.1706 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4706**
