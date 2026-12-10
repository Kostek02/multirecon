# Episode explanation: ep_20261209T145512_dqn_s53

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.40, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 7, 9, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 1.3773
- Step 3: pivot(jump01) — 4.373
- Step 4: host_discovery(internal) — 0.4798
- Step 5: host_discovery(internal) — 0.2646
- Step 6: host_discovery(internal) — 0.1535
- Step 7: host_discovery(internal) — 0.0247
- Step 8: host_discovery(honeypot) — 0.089
- Step 9: host_discovery(honeypot) — 0.487
- Step 10: host_discovery(honeypot) — 0.1824
- Step 11: host_discovery(internal) — 0.103
- Step 12: host_discovery(internal) — 0.349

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
