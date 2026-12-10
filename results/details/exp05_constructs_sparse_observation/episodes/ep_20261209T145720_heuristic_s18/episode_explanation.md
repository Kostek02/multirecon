# Episode explanation: ep_20261209T145720_heuristic_s18

- **Strategy:** heuristic
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 7, 8, 9, 10, 11]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(internal) — R4
- Step 5: service_scan(internal) — R3
- Step 6: host_discovery(internal) — R6
- Step 7: host_discovery(internal) — R6
- Step 8: host_discovery(internal) — R6
- Step 9: host_discovery(internal) — R6
- Step 10: host_discovery(internal) — R6
- Step 11: host_discovery(internal) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
