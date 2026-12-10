# Episode explanation: ep_20261209T150742_dqn_s91

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 15.8756
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: pivot(bridge01) — 4.3146
- Step 6: service_scan(sink) — 2.9506
- Step 7: service_scan(corp) — 2.3819
- Step 8: service_scan(ops) — 1.6384
- Step 9: pivot(relay01) — 1.8888
- Step 10: service_scan(sink) — 1.2659
- Step 11: host_discovery(sink) — 3.0194

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
