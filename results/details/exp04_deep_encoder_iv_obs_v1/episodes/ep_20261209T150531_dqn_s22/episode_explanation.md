# Episode explanation: ep_20261209T150531_dqn_s22

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.00, service=0.65, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(apex01) — 11.9451
- Step 3: service_scan(sink) — 4.1376
- Step 4: service_scan(dmz) — 5.875
- Step 5: service_scan(dmz) — 5.875
- Step 6: pivot(jump01) — 4.2909
- Step 7: service_scan(corp) — 3.3101
- Step 8: service_scan(corp) — 6.4533
- Step 9: pivot(bridge01) — 10.1554
- Step 10: subnet_discovery(ops) — 3.4988

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
