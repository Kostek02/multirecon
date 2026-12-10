# Episode explanation: ep_20261209T150518_q_learning_s7

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.85, reason=budget_exhausted).
Critical asset first reached at step 10.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 3: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 4: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 5: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 6: service_scan(corp) — Q margin=32.8024 runner_up=9.1586
- Step 7: pivot(bridge01) — Q margin=29.261 runner_up=1.5019
- Step 8: host_discovery(ops) — Q margin=22.4279 runner_up=0.3516
- Step 9: pivot(relay01) — Q margin=19.9407 runner_up=0.0
- Step 10: host_discovery(dc) — Q margin=4.3043 runner_up=0.0
- Step 11: service_scan(dc) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6154**
