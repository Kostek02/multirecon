# Episode explanation: ep_20261209T145456_heuristic_s100

- **Strategy:** heuristic
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 8, 9, 10, 11, 12]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(decoy01) — R2
- Step 3: pivot(jump01) — R2
- Step 4: service_scan(dmz) — R3
- Step 5: host_discovery(honeypot) — R4
- Step 6: host_discovery(internal) — R4
- Step 7: host_discovery(honeypot) — R6
- Step 8: host_discovery(honeypot) — R6
- Step 9: host_discovery(honeypot) — R6
- Step 10: host_discovery(honeypot) — R6
- Step 11: host_discovery(honeypot) — R6
- Step 12: host_discovery(honeypot) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
