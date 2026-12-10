# Episode explanation: ep_20261209T150713_heuristic_s64

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 10.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [11, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(apex01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: pivot(jump01) — R2
- Step 5: host_discovery(corp) — R4
- Step 6: pivot(bridge01) — R2
- Step 7: service_scan(corp) — R3
- Step 8: host_discovery(ops) — R4
- Step 9: pivot(relay01) — R2
- Step 10: host_discovery(dc) — R4
- Step 11: host_discovery(sink) — R4
- Step 12: host_discovery(sink) — R4
- Step 13: host_discovery(dc) — R6
- Step 14: host_discovery(dc) — R6
- Step 15: host_discovery(dc) — R6
- Step 16: host_discovery(dc) — R6
- Step 17: host_discovery(dc) — R6
- Step 18: host_discovery(dc) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: DMZ scan reveals apex01 trap and jump01 correct pivot.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
