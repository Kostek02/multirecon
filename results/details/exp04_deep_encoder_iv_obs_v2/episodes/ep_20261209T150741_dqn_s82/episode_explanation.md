# Episode explanation: ep_20261209T150741_dqn_s82

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.80, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [12]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 2.0645
- Step 5: pivot(jump01) — 23.1561
- Step 6: host_discovery(corp) — 0.8901
- Step 7: pivot(bridge01) — 11.2216
- Step 8: service_scan(corp) — 1.8372
- Step 9: service_scan(ops) — 3.7392
- Step 10: pivot(relay01) — 12.9686
- Step 11: service_scan(dc) — 1.438
- Step 12: host_discovery(dc) — 0.4665

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
