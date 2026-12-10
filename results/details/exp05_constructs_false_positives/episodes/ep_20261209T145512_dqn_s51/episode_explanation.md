# Episode explanation: ep_20261209T145512_dqn_s51

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=budget_exhausted).
Critical asset first reached at step 4.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 1.941
- Step 3: pivot(jump01) — 4.4796
- Step 4: host_discovery(internal) — 0.1786
- Step 5: host_discovery(honeypot) — 0.7404
- Step 6: service_scan(honeypot) — 0.1011
- Step 7: host_discovery(internal) — 0.7838
- Step 8: service_scan(internal) — 0.2219

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
