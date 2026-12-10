# Episode explanation: ep_20261209T150010_dqn_s68

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: service_scan(dmz) — 3.6407
- Step 3: pivot(jump01) — 3.5715
- Step 4: service_scan(internal) — 0.9263
- Step 5: subnet_discovery(internal) — 0.4413
- Step 6: service_scan(dmz) — 2.9421

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 is the sole pivot role host unlocking internal subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
