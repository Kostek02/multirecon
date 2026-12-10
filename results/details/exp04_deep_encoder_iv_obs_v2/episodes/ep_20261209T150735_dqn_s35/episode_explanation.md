# Episode explanation: ep_20261209T150735_dqn_s35

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 10.332
- Step 3: service_scan(sink) — 1.4523
- Step 4: host_discovery(dmz) — 2.2305
- Step 5: pivot(jump01) — 22.5906
- Step 6: host_discovery(corp) — 2.5384
- Step 7: pivot(bridge01) — 12.3429
- Step 8: service_scan(ops) — 3.2863
- Step 9: service_scan(corp) — 0.7884
- Step 10: pivot(relay01) — 2.4927
- Step 11: service_scan(sink) — 0.7439
- Step 12: host_discovery(dc) — 6.0903

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
