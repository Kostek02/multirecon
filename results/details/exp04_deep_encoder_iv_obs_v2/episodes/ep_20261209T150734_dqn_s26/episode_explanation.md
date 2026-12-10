# Episode explanation: ep_20261209T150734_dqn_s26

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.70, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [10]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(apex01) — 1.8141
- Step 3: pivot(jump01) — 18.0655
- Step 4: subnet_discovery(corp) — 0.568
- Step 5: host_discovery(corp) — 0.3788
- Step 6: pivot(bridge01) — 4.2092
- Step 7: service_scan(sink) — 2.597
- Step 8: service_scan(ops) — 2.6934
- Step 9: pivot(relay01) — 7.0374
- Step 10: service_scan(sink) — 1.1051
- Step 11: service_scan(sink) — 1.2061

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks corp; reject apex01→sink.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
