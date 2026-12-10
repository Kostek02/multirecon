# Episode explanation: ep_20261209T145719_heuristic_s15

- **Strategy:** heuristic
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 8.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 6, 7, 9]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: service_scan(dmz) — R3
- Step 3: service_scan(dmz) — R3
- Step 4: service_scan(dmz) — R3
- Step 5: pivot(jump01) — R2
- Step 6: host_discovery(internal) — R4
- Step 7: host_discovery(internal) — R4
- Step 8: host_discovery(internal) — R4
- Step 9: host_discovery(dmz) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
