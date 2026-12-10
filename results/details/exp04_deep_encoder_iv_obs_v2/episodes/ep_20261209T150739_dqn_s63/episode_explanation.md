# Episode explanation: ep_20261209T150739_dqn_s63

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.85, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 7.5178
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 3.8539
- Step 5: service_scan(dmz) — 3.1733
- Step 6: pivot(apex01) — 12.3394
- Step 7: service_scan(sink) — 3.8888
- Step 8: service_scan(corp) — 2.0948
- Step 9: service_scan(ops) — 3.4333
- Step 10: pivot(relay01) — 5.3665
- Step 11: subnet_discovery(dc) — 0.0215

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
