# Episode explanation: ep_20261209T150734_dqn_s22

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 14 steps (critical=1.00, service=0.65, reason=budget_exhausted).
Critical asset first reached at step 13.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 14]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 1.7393
- Step 5: host_discovery(dmz) — 1.9111
- Step 6: pivot(jump01) — 22.2474
- Step 7: host_discovery(corp) — 1.4238
- Step 8: host_discovery(corp) — 3.15
- Step 9: pivot(bridge01) — 15.8114
- Step 10: service_scan(ops) — 2.0087
- Step 11: pivot(relay01) — 4.6016
- Step 12: service_scan(sink) — 3.5132
- Step 13: host_discovery(dc) — 0.3841
- Step 14: host_discovery(dc) — 5.4865

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
