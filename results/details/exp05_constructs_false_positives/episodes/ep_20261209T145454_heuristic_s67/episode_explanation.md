# Episode explanation: ep_20261209T145454_heuristic_s67

- **Strategy:** heuristic
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 9.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8, 10]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(decoy01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(honeypot) — R4
- Step 5: service_scan(honeypot) — R3
- Step 6: host_discovery(dmz) — R7
- Step 7: pivot(jump01) — R2
- Step 8: host_discovery(internal) — R4
- Step 9: host_discovery(internal) — R4
- Step 10: host_discovery(dmz) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
