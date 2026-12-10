# Episode explanation: ep_20261209T150732_dqn_s11

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.70, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 7.5178
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 3.8539
- Step 5: service_scan(dmz) — 3.1733
- Step 6: service_scan(dmz) — 3.1733
- Step 7: service_scan(dmz) — 3.2311
- Step 8: pivot(apex01) — 11.4814
- Step 9: service_scan(sink) — 3.7606
- Step 10: service_scan(ops) — 1.6273
- Step 11: host_discovery(corp) — 6.1423

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
