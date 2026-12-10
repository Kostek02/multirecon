# Episode explanation: ep_20261209T145739_dqn_s35

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 2, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 1.9585
- Step 3: service_scan(dmz) — 1.9814
- Step 4: service_scan(dmz) — 2.6907
- Step 5: pivot(jump01) — 5.2458
- Step 6: host_discovery(internal) — 1.6226
- Step 7: host_discovery(internal) — 3.4857

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
