# Episode explanation: ep_20261209T150732_dqn_s10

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
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 18.0655
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: host_discovery(corp) — 0.3788
- Step 6: pivot(bridge01) — 4.4748
- Step 7: service_scan(sink) — 3.8332
- Step 8: service_scan(ops) — 4.1232
- Step 9: service_scan(corp) — 1.4686
- Step 10: pivot(relay01) — 4.2874
- Step 11: service_scan(dc) — 1.4901

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.7273**
