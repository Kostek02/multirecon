# Episode explanation: ep_20261209T145741_dqn_s65

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=0.00, service=0.75, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 4, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 0.9081
- Step 3: service_scan(dmz) — 1.0388
- Step 4: service_scan(dmz) — 0.8531
- Step 5: service_scan(dmz) — 0.5724
- Step 6: host_discovery(dmz) — 21.7182

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
