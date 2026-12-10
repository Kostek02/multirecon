# Episode explanation: ep_20261209T150734_dqn_s20

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 2.2318
- Step 5: host_discovery(dmz) — 2.2318
- Step 6: pivot(jump01) — 20.7508
- Step 7: host_discovery(corp) — 2.5395
- Step 8: pivot(bridge01) — 8.2596
- Step 9: service_scan(corp) — 3.3795
- Step 10: service_scan(ops) — 3.1467
- Step 11: pivot(relay01) — 12.9305
- Step 12: service_scan(dc) — 1.7394

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
