# Episode explanation: ep_20261209T150742_dqn_s95

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.95, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 3.1656
- Step 3: host_discovery(corp) — 0.1317
- Step 4: pivot(bridge01) — 3.2601
- Step 5: service_scan(dmz) — 3.0439
- Step 6: pivot(apex01) — 12.3394
- Step 7: service_scan(sink) — 3.8888
- Step 8: service_scan(corp) — 2.0948
- Step 9: service_scan(ops) — 3.2704
- Step 10: service_scan(ops) — 2.7989
- Step 11: host_discovery(sink) — 1.3697

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
