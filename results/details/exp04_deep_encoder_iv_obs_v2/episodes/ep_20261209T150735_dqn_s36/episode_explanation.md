# Episode explanation: ep_20261209T150735_dqn_s36

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.80, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: service_scan(dmz) — 3.1736
- Step 3: pivot(apex01) — 1.5694
- Step 4: pivot(jump01) — 17.9014
- Step 5: subnet_discovery(corp) — 0.4105
- Step 6: pivot(bridge01) — 4.759
- Step 7: service_scan(sink) — 3.1222
- Step 8: service_scan(corp) — 0.1743
- Step 9: service_scan(ops) — 2.7939
- Step 10: service_scan(ops) — 3.0719

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
