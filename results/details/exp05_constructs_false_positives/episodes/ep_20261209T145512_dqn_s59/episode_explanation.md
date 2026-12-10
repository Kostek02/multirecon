# Episode explanation: ep_20261209T145512_dqn_s59

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.40, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 8]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.1346
- Step 3: host_discovery(dmz) — 1.3206
- Step 4: pivot(jump01) — 3.8327
- Step 5: host_discovery(dmz) — 0.5272
- Step 6: host_discovery(dmz) — 0.2677
- Step 7: host_discovery(internal) — 0.2484
- Step 8: host_discovery(honeypot) — 0.8044
- Step 9: host_discovery(honeypot) — 1.0605
- Step 10: service_scan(honeypot) — 1.2278

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
