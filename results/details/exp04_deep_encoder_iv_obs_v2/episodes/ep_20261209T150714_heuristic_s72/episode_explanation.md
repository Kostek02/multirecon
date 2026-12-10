# Episode explanation: ep_20261209T150714_heuristic_s72

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 15 steps (critical=1.00, service=0.45, reason=budget_exhausted).
Critical asset first reached at step 11.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 12, 13, 14, 15]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(corp) — R4
- Step 5: pivot(bridge01) — R2
- Step 6: service_scan(corp) — R3
- Step 7: service_scan(corp) — R3
- Step 8: service_scan(corp) — R3
- Step 9: host_discovery(ops) — R4
- Step 10: pivot(relay01) — R2
- Step 11: host_discovery(dc) — R4
- Step 12: host_discovery(dc) — R6
- Step 13: host_discovery(dc) — R6
- Step 14: host_discovery(dc) — R6
- Step 15: host_discovery(dc) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: DMZ scan reveals apex01 trap and jump01 correct pivot.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5333**
