# Episode explanation: ep_20261209T145509_dqn_s23

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.40, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.40 at stop)

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.1346
- Step 3: host_discovery(dmz) — 1.3206
- Step 4: pivot(jump01) — 3.8327
- Step 5: host_discovery(dmz) — 0.5272
- Step 6: host_discovery(dmz) — 0.2677
- Step 7: host_discovery(internal) — 0.2484
- Step 8: host_discovery(honeypot) — 0.957
- Step 9: service_scan(honeypot) — 1.1017
- Step 10: stop — 0.5076

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
