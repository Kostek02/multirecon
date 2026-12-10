# Episode explanation: ep_20261209T150532_dqn_s29

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.65, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(apex01) — 2.493
- Step 3: pivot(jump01) — 9.5229
- Step 4: service_scan(corp) — 8.7117
- Step 5: service_scan(corp) — 3.5709
- Step 6: pivot(bridge01) — 7.2142
- Step 7: service_scan(ops) — 2.7575
- Step 8: pivot(relay01) — 16.2406
- Step 9: subnet_discovery(ops) — 0.0433
- Step 10: subnet_discovery(ops) — 0.0433
- Step 11: subnet_discovery(ops) — 1.77

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
