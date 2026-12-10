# Episode explanation: ep_20261209T150204_heuristic_s17

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 22 steps (critical=0.00, service=0.69, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: service_scan(dmz) — R3
- Step 3: host_discovery(corp) — R4
- Step 4: service_scan(corp) — R3
- Step 5: service_scan(corp) — R3
- Step 6: host_discovery(ops) — R4
- Step 7: service_scan(ops) — R3
- Step 8: host_discovery(corp) — R7
- Step 9: host_discovery(corp) — R7
- Step 10: host_discovery(corp) — R7
- Step 11: host_discovery(corp) — R7
- Step 12: host_discovery(corp) — R7
- Step 13: host_discovery(corp) — R7
- Step 14: host_discovery(corp) — R7
- Step 15: host_discovery(corp) — R7
- Step 16: host_discovery(corp) — R7
- Step 17: host_discovery(corp) — R7
- Step 18: host_discovery(corp) — R7
- Step 19: host_discovery(corp) — R7
- Step 20: host_discovery(corp) — R7
- Step 21: host_discovery(corp) — R7
- Step 22: host_discovery(corp) — R7

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.

## Metrics

- Regret vs oracle: **16** steps
- Exploitation success: **False**
- Oracle alignment score: **0.2727**
