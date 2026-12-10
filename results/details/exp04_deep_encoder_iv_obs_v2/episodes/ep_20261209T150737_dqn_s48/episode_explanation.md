# Episode explanation: ep_20261209T150737_dqn_s48

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 15.8756
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: subnet_discovery(corp) — 0.3359
- Step 6: pivot(bridge01) — 4.3808
- Step 7: service_scan(sink) — 3.0991
- Step 8: service_scan(corp) — 3.4071
- Step 9: service_scan(ops) — 3.7706
- Step 10: pivot(relay01) — 16.332
- Step 11: host_discovery(dc) — 0.2495
- Step 12: host_discovery(dc) — 5.5935

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
