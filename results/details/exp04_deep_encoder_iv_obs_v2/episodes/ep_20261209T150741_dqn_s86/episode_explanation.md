# Episode explanation: ep_20261209T150741_dqn_s86

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.90, reason=stop).
Critical asset first reached at step 10.

## Stopping

stop (service=0.90 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 18.0655
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: pivot(bridge01) — 4.1436
- Step 6: service_scan(sink) — 2.5417
- Step 7: service_scan(corp) — 2.7586
- Step 8: service_scan(ops) — 4.077
- Step 9: pivot(relay01) — 12.4695
- Step 10: service_scan(dc) — 1.0589
- Step 11: stop — 1.0702

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
