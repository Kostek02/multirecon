# Episode explanation: ep_20261209T150741_dqn_s88

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=0.00, service=0.95, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11]

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 7.5178
- Step 3: host_discovery(corp) — 0.1234
- Step 4: pivot(bridge01) — 4.4061
- Step 5: service_scan(dmz) — 3.1733
- Step 6: pivot(apex01) — 12.3756
- Step 7: service_scan(sink) — 2.9124
- Step 8: service_scan(corp) — 0.4785
- Step 9: service_scan(ops) — 2.2491
- Step 10: service_scan(sink) — 1.6673
- Step 11: host_discovery(sink) — 1.3697

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.7273**
