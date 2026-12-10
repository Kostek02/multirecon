# Episode explanation: ep_20261209T145740_dqn_s53

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.25, reason=budget_exhausted).
Critical asset first reached at step 5.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 6, 7, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 0.5433
- Step 3: service_scan(dmz) — 0.0726
- Step 4: pivot(jump01) — 0.3781
- Step 5: host_discovery(internal) — 1.2229
- Step 6: host_discovery(internal) — 0.6962
- Step 7: host_discovery(internal) — 0.5366
- Step 8: host_discovery(internal) — 0.4142
- Step 9: host_discovery(internal) — 0.3031

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
