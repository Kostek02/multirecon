# Episode explanation: ep_20261209T150738_dqn_s62

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.90, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 1.6992
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 1.7506
- Step 5: service_scan(dmz) — 2.7065
- Step 6: pivot(apex01) — 12.5756
- Step 7: service_scan(sink) — 2.344
- Step 8: service_scan(corp) — 1.9086
- Step 9: service_scan(ops) — 3.9573
- Step 10: pivot(relay01) — 18.6233
- Step 11: host_discovery(dc) — 0.0466
- Step 12: host_discovery(dc) — 6.9225

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
