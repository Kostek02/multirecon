# Episode explanation: ep_20261209T150742_dqn_s89

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.85, reason=budget_exhausted).
Critical asset first reached at step 12.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 3.8322
- Step 2: pivot(jump01) — 3.1656
- Step 3: host_discovery(corp) — 0.1317
- Step 4: pivot(bridge01) — 4.6408
- Step 5: service_scan(dmz) — 2.3679
- Step 6: pivot(apex01) — 12.3384
- Step 7: service_scan(sink) — 2.6561
- Step 8: service_scan(corp) — 4.2425
- Step 9: service_scan(ops) — 3.2019
- Step 10: pivot(relay01) — 10.1335
- Step 11: host_discovery(sink) — 0.963
- Step 12: host_discovery(dc) — 4.2592

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate corp for bridge01 pivot.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
