# Episode explanation: ep_20261209T150733_dqn_s16

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.85, reason=stop).
Critical asset first reached at step 10.

## Stopping

stop (service=0.85 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 18.0655
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: pivot(bridge01) — 4.4919
- Step 6: service_scan(sink) — 3.6927
- Step 7: service_scan(ops) — 1.3767
- Step 8: pivot(relay01) — 2.1422
- Step 9: service_scan(corp) — 0.5703
- Step 10: service_scan(dc) — 1.3759
- Step 11: stop — 1.1789

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
