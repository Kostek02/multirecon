# Episode explanation: ep_20261209T150526_q_learning_s85

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.65, reason=stop).
Critical asset first reached at step 12.

## Stopping

stop (service=0.65 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: service_scan(dmz) — Q margin=127.5429 runner_up=54.8966
- Step 3: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 4: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 5: pivot(jump01) — Q margin=98.5225 runner_up=18.9613
- Step 6: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 7: host_discovery(corp) — Q margin=28.9324 runner_up=5.6351
- Step 8: pivot(bridge01) — Q margin=67.8364 runner_up=9.7894
- Step 9: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 10: service_scan(ops) — Q margin=23.1869 runner_up=3.0951
- Step 11: pivot(relay01) — Q margin=26.8026 runner_up=0.0
- Step 12: host_discovery(dc) — Q margin=5.9064 runner_up=0.1436
- Step 13: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6154**
