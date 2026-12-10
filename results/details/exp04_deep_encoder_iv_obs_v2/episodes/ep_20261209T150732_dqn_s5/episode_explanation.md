# Episode explanation: ep_20261209T150732_dqn_s5

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.80, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 10.332
- Step 3: service_scan(sink) — 1.4523
- Step 4: host_discovery(dmz) — 2.2305
- Step 5: host_discovery(dmz) — 2.2305
- Step 6: pivot(jump01) — 22.6037
- Step 7: host_discovery(corp) — 2.6277
- Step 8: pivot(bridge01) — 10.7023
- Step 9: service_scan(ops) — 2.265
- Step 10: service_scan(ops) — 1.9261
- Step 11: pivot(relay01) — 5.7638
- Step 12: service_scan(corp) — 2.7822

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
