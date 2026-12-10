# Episode explanation: ep_20261209T145741_dqn_s64

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 7, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 0.3616
- Step 3: pivot(jump01) — 3.6518
- Step 4: host_discovery(internal) — 2.5244
- Step 5: host_discovery(internal) — 1.4173
- Step 6: host_discovery(internal) — 1.4196
- Step 7: host_discovery(internal) — 1.4166
- Step 8: host_discovery(internal) — 1.4156
- Step 9: host_discovery(internal) — 1.388
- Step 10: host_discovery(internal) — 1.3429
- Step 11: host_discovery(internal) — 1.2741

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
