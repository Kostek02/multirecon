# Episode explanation: ep_20261209T145738_dqn_s29

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 6, 7]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 0.9081
- Step 3: service_scan(dmz) — 1.0388
- Step 4: service_scan(dmz) — 1.057
- Step 5: pivot(jump01) — 10.0005
- Step 6: host_discovery(internal) — 0.8195
- Step 7: host_discovery(internal) — 6.6583

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
