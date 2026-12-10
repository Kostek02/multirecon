# Episode explanation: ep_20261209T150534_dqn_s44

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.55, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(jump01) — 11.4829
- Step 3: service_scan(corp) — 6.1525
- Step 4: service_scan(corp) — 6.1525
- Step 5: pivot(bridge01) — 7.6445
- Step 6: service_scan(ops) — 3.6674
- Step 7: pivot(relay01) — 2.5073
- Step 8: service_scan(ops) — 0.6353
- Step 9: service_scan(ops) — 0.6353
- Step 10: subnet_discovery(ops) — 3.9902

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: bridge01 unlocks ops.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
