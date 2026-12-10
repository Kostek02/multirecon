# Episode explanation: ep_20261209T150738_dqn_s58

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.90, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 15.2556
- Step 3: service_scan(sink) — 0.9641
- Step 4: host_discovery(dmz) — 0.252
- Step 5: pivot(jump01) — 21.2833
- Step 6: subnet_discovery(corp) — 0.1114
- Step 7: pivot(bridge01) — 7.4212
- Step 8: service_scan(corp) — 0.0767
- Step 9: service_scan(ops) — 0.6024
- Step 10: pivot(relay01) — 7.5703
- Step 11: service_scan(sink) — 4.5538

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
