# Episode explanation: ep_20261209T150734_dqn_s25

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 10.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 12.1521
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: pivot(bridge01) — 4.8989
- Step 6: service_scan(sink) — 2.5799
- Step 7: service_scan(corp) — 2.7844
- Step 8: service_scan(ops) — 4.6072
- Step 9: pivot(relay01) — 14.5949
- Step 10: service_scan(dc) — 0.1751
- Step 11: host_discovery(sink) — 1.0035

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
