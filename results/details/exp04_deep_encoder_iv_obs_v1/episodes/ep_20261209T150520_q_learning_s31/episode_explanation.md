# Episode explanation: ep_20261209T150520_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.70, reason=stop).
Critical asset first reached at step 12.

## Stopping

stop (service=0.70 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 3: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 4: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 5: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 6: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 7: pivot(bridge01) — Q margin=32.4239 runner_up=34.5675
- Step 8: host_discovery(corp) — Q margin=41.8162 runner_up=7.6811
- Step 9: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 10: service_scan(ops) — Q margin=23.1869 runner_up=3.0951
- Step 11: pivot(relay01) — Q margin=32.7295 runner_up=0.0
- Step 12: host_discovery(dc) — Q margin=6.7078 runner_up=0.0
- Step 13: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6154**
