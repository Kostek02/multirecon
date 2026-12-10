# Episode explanation: ep_20261209T150008_dqn_s46

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.80, reason=budget_exhausted).
Critical asset first reached at step 3.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 1.3744
- Step 3: service_scan(internal) — 0.5706
- Step 4: subnet_discovery(internal) — 0.1658
- Step 5: service_scan(dmz) — 3.1981
- Step 6: service_scan(dmz) — 3.1653

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Critical asset discovered; continued enumeration has diminishing VoI.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
