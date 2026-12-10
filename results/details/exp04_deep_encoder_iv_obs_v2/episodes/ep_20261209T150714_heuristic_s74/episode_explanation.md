# Episode explanation: ep_20261209T150714_heuristic_s74

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=0.00, service=0.45, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 10, 11, 12, 13, 14, 15, 16]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(apex01) — R2
- Step 3: pivot(jump01) — R2
- Step 4: service_scan(dmz) — R3
- Step 5: service_scan(dmz) — R3
- Step 6: service_scan(dmz) — R3
- Step 7: host_discovery(corp) — R4
- Step 8: service_scan(corp) — R3
- Step 9: host_discovery(sink) — R4
- Step 10: host_discovery(sink) — R6
- Step 11: host_discovery(sink) — R6
- Step 12: host_discovery(sink) — R6
- Step 13: host_discovery(sink) — R6
- Step 14: host_discovery(sink) — R6
- Step 15: host_discovery(sink) — R6
- Step 16: host_discovery(sink) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: DMZ scan reveals apex01 trap and jump01 correct pivot.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
