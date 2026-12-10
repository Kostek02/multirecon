# Episode explanation: ep_20261209T150531_dqn_s19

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
- Step 2: pivot(apex01) — 0.4622
- Step 3: pivot(jump01) — 7.4704
- Step 4: service_scan(corp) — 7.7173
- Step 5: pivot(bridge01) — 7.6634
- Step 6: service_scan(ops) — 3.9043
- Step 7: pivot(relay01) — 13.1303
- Step 8: service_scan(ops) — 0.4369
- Step 9: service_scan(ops) — 0.4369
- Step 10: service_scan(ops) — 0.4369

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
