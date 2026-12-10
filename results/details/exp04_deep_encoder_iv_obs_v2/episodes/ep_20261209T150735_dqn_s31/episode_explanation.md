# Episode explanation: ep_20261209T150735_dqn_s31

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.85, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: service_scan(dmz) — 3.8322
- Step 3: pivot(apex01) — 1.5694
- Step 4: pivot(jump01) — 17.9014
- Step 5: subnet_discovery(corp) — 0.4105
- Step 6: pivot(bridge01) — 4.6289
- Step 7: service_scan(sink) — 3.8763
- Step 8: service_scan(ops) — 1.5193
- Step 9: pivot(relay01) — 5.8533
- Step 10: service_scan(corp) — 2.6069
- Step 11: host_discovery(dc) — 6.8213

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
