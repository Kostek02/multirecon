# Episode explanation: ep_20261209T150522_q_learning_s47

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.70, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [13]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=60.0373 runner_up=4.6308
- Step 5: host_discovery(corp) — Q margin=36.2363 runner_up=7.6085
- Step 6: host_discovery(corp) — Q margin=12.7848 runner_up=2.1135
- Step 7: service_scan(corp) — Q margin=24.5514 runner_up=3.3
- Step 8: subnet_discovery(sink) — Q margin=21.2809 runner_up=1.2825
- Step 9: pivot(bridge01) — Q margin=37.5996 runner_up=1.7877
- Step 10: host_discovery(ops) — Q margin=37.2915 runner_up=0.0
- Step 11: pivot(relay01) — Q margin=32.7295 runner_up=0.0
- Step 12: host_discovery(dc) — Q margin=6.7078 runner_up=0.0
- Step 13: service_scan(corp) — Q margin=0.9632 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6154**
