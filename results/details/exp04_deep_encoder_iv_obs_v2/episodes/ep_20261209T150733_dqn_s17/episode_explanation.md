# Episode explanation: ep_20261209T150733_dqn_s17

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 7.5178
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 3.8539
- Step 5: service_scan(dmz) — 3.1733
- Step 6: pivot(apex01) — 12.3394
- Step 7: service_scan(sink) — 3.8888
- Step 8: service_scan(ops) — 3.163
- Step 9: service_scan(ops) — 4.1553
- Step 10: pivot(relay01) — 12.8133
- Step 11: host_discovery(sink) — 1.9416
- Step 12: host_discovery(sink) — 1.9308

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
