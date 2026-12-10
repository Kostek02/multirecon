# Episode explanation: ep_20261209T150734_dqn_s23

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
- Step 2: pivot(jump01) — 4.8529
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 3.4338
- Step 5: service_scan(dmz) — 3.1733
- Step 6: pivot(apex01) — 12.3394
- Step 7: service_scan(sink) — 3.8888
- Step 8: service_scan(ops) — 1.0765
- Step 9: pivot(relay01) — 5.0649
- Step 10: service_scan(corp) — 2.7482
- Step 11: host_discovery(dc) — 0.0466
- Step 12: host_discovery(dc) — 5.3206

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
