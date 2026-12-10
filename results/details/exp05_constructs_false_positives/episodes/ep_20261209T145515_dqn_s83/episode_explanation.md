# Episode explanation: ep_20261209T145515_dqn_s83

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.40, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 8, 9, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 1.3773
- Step 3: pivot(jump01) — 4.1076
- Step 4: host_discovery(internal) — 0.4025
- Step 5: host_discovery(internal) — 0.2666
- Step 6: host_discovery(internal) — 0.104
- Step 7: host_discovery(honeypot) — 0.0334
- Step 8: host_discovery(honeypot) — 0.3379
- Step 9: host_discovery(internal) — 0.2457
- Step 10: host_discovery(internal) — 0.4945
- Step 11: host_discovery(internal) — 0.7835
- Step 12: host_discovery(internal) — 0.7419

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
