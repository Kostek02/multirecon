# Episode explanation: ep_20261209T150736_dqn_s44

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 7.5178
- Step 3: host_discovery(corp) — 0.1234
- Step 4: host_discovery(corp) — 0.1234
- Step 5: pivot(bridge01) — 4.2483
- Step 6: service_scan(dmz) — 3.1733
- Step 7: pivot(apex01) — 12.4609
- Step 8: service_scan(sink) — 3.0529
- Step 9: service_scan(corp) — 3.6339
- Step 10: service_scan(ops) — 3.961
- Step 11: pivot(relay01) — 20.3651
- Step 12: host_discovery(dc) — 6.9225

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
