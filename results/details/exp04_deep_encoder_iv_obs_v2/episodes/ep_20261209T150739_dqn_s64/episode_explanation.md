# Episode explanation: ep_20261209T150739_dqn_s64

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 10.332
- Step 3: service_scan(sink) — 1.4523
- Step 4: host_discovery(dmz) — 2.2112
- Step 5: pivot(jump01) — 20.8416
- Step 6: host_discovery(corp) — 2.0114
- Step 7: pivot(bridge01) — 16.8041
- Step 8: service_scan(ops) — 3.1102
- Step 9: pivot(relay01) — 7.4258
- Step 10: service_scan(sink) — 1.4198
- Step 11: service_scan(corp) — 3.4808
- Step 12: host_discovery(dc) — 5.3324

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
