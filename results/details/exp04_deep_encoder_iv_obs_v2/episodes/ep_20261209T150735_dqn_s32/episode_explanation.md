# Episode explanation: ep_20261209T150735_dqn_s32

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.80, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 2.2318
- Step 5: pivot(jump01) — 19.2989
- Step 6: host_discovery(corp) — 2.4586
- Step 7: pivot(bridge01) — 3.0743
- Step 8: service_scan(corp) — 1.7852
- Step 9: service_scan(ops) — 2.6697
- Step 10: pivot(relay01) — 5.153
- Step 11: service_scan(sink) — 5.0901
- Step 12: host_discovery(dc) — 5.737

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
