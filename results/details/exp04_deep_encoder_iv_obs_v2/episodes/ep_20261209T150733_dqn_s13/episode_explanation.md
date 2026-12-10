# Episode explanation: ep_20261209T150733_dqn_s13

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
- Step 5: pivot(bridge01) — 4.4919
- Step 6: service_scan(sink) — 3.6927
- Step 7: service_scan(corp) — 1.3229
- Step 8: service_scan(ops) — 3.4333
- Step 9: pivot(relay01) — 14.8895
- Step 10: service_scan(dc) — 1.509
- Step 11: stop — 1.5028

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
