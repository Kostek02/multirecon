# Episode explanation: ep_20261209T150737_dqn_s50

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 16.9517
- Step 4: subnet_discovery(corp) — 0.5679
- Step 5: service_scan(sink) — 1.8341
- Step 6: host_discovery(corp) — 2.4467
- Step 7: pivot(bridge01) — 15.2684
- Step 8: service_scan(ops) — 2.5529
- Step 9: service_scan(ops) — 0.8354
- Step 10: pivot(relay01) — 6.4551
- Step 11: service_scan(sink) — 1.6292

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
