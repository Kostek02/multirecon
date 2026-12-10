# Episode explanation: ep_20261209T150530_dqn_s11

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(jump01) — 11.4829
- Step 3: service_scan(corp) — 6.1525
- Step 4: pivot(bridge01) — 7.706
- Step 5: service_scan(ops) — 3.6674
- Step 6: service_scan(ops) — 1.6972
- Step 7: pivot(relay01) — 8.1359
- Step 8: service_scan(ops) — 0.6376
- Step 9: service_scan(ops) — 0.6376
- Step 10: subnet_discovery(ops) — 3.6622

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: relay01 unlocks dc.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
