# Episode explanation: ep_20261209T150736_dqn_s41

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 11.

## Stopping

stop (service=0.80 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 2.2305
- Step 5: pivot(jump01) — 20.9863
- Step 6: host_discovery(corp) — 2.9233
- Step 7: pivot(bridge01) — 4.9235
- Step 8: service_scan(corp) — 3.1892
- Step 9: service_scan(ops) — 3.953
- Step 10: pivot(relay01) — 12.9489
- Step 11: service_scan(dc) — 1.8757
- Step 12: stop — 0.1716

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
