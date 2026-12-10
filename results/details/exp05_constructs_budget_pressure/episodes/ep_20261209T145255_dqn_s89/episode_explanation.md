# Episode explanation: ep_20261209T145255_dqn_s89

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 5.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: service_scan(dmz) — 3.8907
- Step 3: service_scan(dmz) — 4.6273
- Step 4: pivot(jump01) — 12.3487
- Step 5: subnet_discovery(internal) — 0.436

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
