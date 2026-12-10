# Episode explanation: ep_20261209T145738_dqn_s34

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 5, 6, 7, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 1.9585
- Step 3: pivot(jump01) — 3.1388
- Step 4: host_discovery(internal) — 2.2267
- Step 5: host_discovery(internal) — 1.3182
- Step 6: host_discovery(internal) — 1.2708
- Step 7: host_discovery(internal) — 1.1881
- Step 8: host_discovery(internal) — 1.1122
- Step 9: host_discovery(internal) — 1.041
- Step 10: host_discovery(internal) — 0.9722
- Step 11: host_discovery(internal) — 0.9035

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3636**
