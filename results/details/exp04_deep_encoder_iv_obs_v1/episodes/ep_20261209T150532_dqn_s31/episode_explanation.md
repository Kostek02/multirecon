# Episode explanation: ep_20261209T150532_dqn_s31

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: service_scan(dmz) — 4.1738
- Step 3: pivot(apex01) — 2.493
- Step 4: pivot(jump01) — 9.5229
- Step 5: service_scan(corp) — 8.7117
- Step 6: pivot(bridge01) — 7.2142
- Step 7: service_scan(ops) — 2.7575
- Step 8: pivot(relay01) — 13.1303
- Step 9: service_scan(ops) — 0.4369
- Step 10: service_scan(ops) — 0.4369

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
