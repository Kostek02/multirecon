# Episode explanation: ep_20261209T150742_dqn_s92

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.80, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 16.9517
- Step 4: subnet_discovery(corp) — 0.5679
- Step 5: pivot(bridge01) — 4.583
- Step 6: service_scan(sink) — 2.1919
- Step 7: service_scan(corp) — 3.6708
- Step 8: service_scan(ops) — 3.3712
- Step 9: service_scan(ops) — 2.2088
- Step 10: pivot(relay01) — 10.9836
- Step 11: host_discovery(dc) — 4.0563

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
