# Episode explanation: ep_20261209T150518_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=0.00, service=0.55, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.55 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=83.2845 runner_up=147.644
- Step 2: service_scan(dmz) — Q margin=127.5429 runner_up=54.8966
- Step 3: pivot(apex01) — Q margin=90.0449 runner_up=93.8751
- Step 4: service_scan(sink) — Q margin=111.8594 runner_up=51.6963
- Step 5: pivot(jump01) — Q margin=102.9919 runner_up=12.479
- Step 6: service_scan(sink) — Q margin=84.4991 runner_up=9.9825
- Step 7: subnet_discovery(corp) — Q margin=67.742 runner_up=24.1013
- Step 8: pivot(bridge01) — Q margin=32.4239 runner_up=34.5675
- Step 9: host_discovery(corp) — Q margin=41.8162 runner_up=7.6811
- Step 10: host_discovery(corp) — Q margin=41.8162 runner_up=7.6811
- Step 11: host_discovery(ops) — Q margin=43.8861 runner_up=8.569
- Step 12: pivot(relay01) — Q margin=35.2989 runner_up=2.28
- Step 13: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6154**
