# Episode explanation: ep_20261209T150523_q_learning_s58

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 11.

## Stopping

stop (service=0.60 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: service_scan(dmz) — Q margin=127.5429 runner_up=54.8966
- Step 3: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 4: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 5: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 6: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 7: pivot(bridge01) — Q margin=32.4239 runner_up=34.5675
- Step 8: host_discovery(corp) — Q margin=41.8162 runner_up=7.6811
- Step 9: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 10: pivot(relay01) — Q margin=35.2989 runner_up=2.28
- Step 11: service_scan(dc) — Q margin=8.7391 runner_up=1.7792
- Step 12: stop — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
