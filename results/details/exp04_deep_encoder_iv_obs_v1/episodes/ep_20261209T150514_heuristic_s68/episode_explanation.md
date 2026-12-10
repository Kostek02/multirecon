# Episode explanation: ep_20261209T150514_heuristic_s68

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 14 steps (critical=1.00, service=0.45, reason=budget_exhausted).
Critical asset first reached at step 14.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(apex01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(sink) — R4
- Step 5: service_scan(sink) — R3
- Step 6: service_scan(sink) — R3
- Step 7: service_scan(sink) — R3
- Step 8: host_discovery(dmz) — R7
- Step 9: pivot(jump01) — R2
- Step 10: host_discovery(corp) — R4
- Step 11: pivot(bridge01) — R2
- Step 12: host_discovery(ops) — R4
- Step 13: pivot(relay01) — R2
- Step 14: host_discovery(dc) — R4

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: DMZ scan reveals apex01 trap and jump01 correct pivot.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
