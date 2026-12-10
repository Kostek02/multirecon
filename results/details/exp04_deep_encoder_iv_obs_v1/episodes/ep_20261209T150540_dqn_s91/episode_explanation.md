# Episode explanation: ep_20261209T150540_dqn_s91

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 9, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — 4.1738
- Step 2: pivot(apex01) — 3.0102
- Step 3: pivot(jump01) — 8.311
- Step 4: service_scan(corp) — 6.8129
- Step 5: pivot(bridge01) — 9.8367
- Step 6: service_scan(ops) — 4.4778
- Step 7: pivot(relay01) — 17.6543
- Step 8: subnet_discovery(ops) — 0.6167
- Step 9: subnet_discovery(ops) — 0.6167
- Step 10: subnet_discovery(ops) — 0.6167
- Step 11: subnet_discovery(ops) — 0.6167
- Step 12: host_discovery(ops) — 0.372

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
