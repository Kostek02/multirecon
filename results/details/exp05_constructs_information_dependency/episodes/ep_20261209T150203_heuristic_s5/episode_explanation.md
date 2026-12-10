# Episode explanation: ep_20261209T150203_heuristic_s5

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 18 steps (critical=0.00, service=0.50, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 18]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: service_scan(dmz) — R3
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(corp) — R4
- Step 5: service_scan(corp) — R3
- Step 6: service_scan(corp) — R3
- Step 7: service_scan(corp) — R3
- Step 8: service_scan(corp) — R3
- Step 9: host_discovery(ops) — R4
- Step 10: host_discovery(ops) — R4
- Step 11: host_discovery(ops) — R6
- Step 12: host_discovery(ops) — R6
- Step 13: host_discovery(ops) — R6
- Step 14: host_discovery(ops) — R6
- Step 15: host_discovery(ops) — R6
- Step 16: host_discovery(ops) — R6
- Step 17: host_discovery(ops) — R6
- Step 18: host_discovery(ops) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.

## Metrics

- Regret vs oracle: **12** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
