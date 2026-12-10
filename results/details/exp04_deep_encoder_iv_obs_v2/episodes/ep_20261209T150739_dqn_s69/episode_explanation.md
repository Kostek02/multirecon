# Episode explanation: ep_20261209T150739_dqn_s69

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 10.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 16.9517
- Step 4: subnet_discovery(corp) — 0.5679
- Step 5: pivot(bridge01) — 5.5359
- Step 6: service_scan(sink) — 2.2805
- Step 7: service_scan(corp) — 4.526
- Step 8: service_scan(ops) — 4.0984
- Step 9: pivot(relay01) — 3.7004
- Step 10: service_scan(dc) — 1.0483
- Step 11: host_discovery(ops) — 4.4221

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
