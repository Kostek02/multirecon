# Episode explanation: ep_20261209T150740_dqn_s80

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.65, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 2.2318
- Step 5: host_discovery(dmz) — 2.2318
- Step 6: pivot(jump01) — 20.2295
- Step 7: host_discovery(corp) — 2.8432
- Step 8: pivot(bridge01) — 15.1866
- Step 9: service_scan(ops) — 3.2134
- Step 10: service_scan(ops) — 0.2609
- Step 11: pivot(relay01) — 3.4225
- Step 12: service_scan(sink) — 3.9209

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
