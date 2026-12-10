# Episode explanation: ep_20261209T150532_dqn_s34

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.95, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(apex01) — 10.2273
- Step 3: service_scan(sink) — 4.7236
- Step 4: service_scan(dmz) — 4.7675
- Step 5: pivot(jump01) — 8.7706
- Step 6: service_scan(corp) — 6.4533
- Step 7: pivot(bridge01) — 12.0318
- Step 8: service_scan(ops) — 0.4246
- Step 9: pivot(relay01) — 10.0095
- Step 10: service_scan(ops) — 0.1347

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
