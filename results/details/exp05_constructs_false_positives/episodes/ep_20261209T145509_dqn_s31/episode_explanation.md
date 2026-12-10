# Episode explanation: ep_20261209T145509_dqn_s31

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.80, reason=budget_exhausted).
Critical asset first reached at step 8.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 7]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: service_scan(dmz) — 0.5432
- Step 3: pivot(decoy01) — 2.0536
- Step 4: pivot(jump01) — 4.6529
- Step 5: host_discovery(honeypot) — 0.0106
- Step 6: service_scan(honeypot) — 0.2421
- Step 7: host_discovery(internal) — 1.049
- Step 8: host_discovery(internal) — 1.354

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
