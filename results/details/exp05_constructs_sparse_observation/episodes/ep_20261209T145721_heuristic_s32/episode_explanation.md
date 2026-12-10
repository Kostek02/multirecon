# Episode explanation: ep_20261209T145721_heuristic_s32

- **Strategy:** heuristic
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5, 7, 8, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: host_discovery(dmz) — R4
- Step 2: pivot(jump01) — R2
- Step 3: service_scan(dmz) — R3
- Step 4: host_discovery(internal) — R4
- Step 5: host_discovery(internal) — R4
- Step 6: host_discovery(internal) — R4
- Step 7: host_discovery(internal) — R6
- Step 8: host_discovery(internal) — R6
- Step 9: host_discovery(internal) — R6
- Step 10: host_discovery(internal) — R6
- Step 11: host_discovery(internal) — R6
- Step 12: host_discovery(internal) — R6
- Step 13: host_discovery(internal) — R6

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3077**
