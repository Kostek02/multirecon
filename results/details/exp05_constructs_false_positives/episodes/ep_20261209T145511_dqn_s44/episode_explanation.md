# Episode explanation: ep_20261209T145511_dqn_s44

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 9.

## Stopping

stop (service=0.60 at stop)

Information plateau steps (zero new facts on scan): [3, 4]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.5989
- Step 3: host_discovery(dmz) — 1.2511
- Step 4: host_discovery(dmz) — 1.2569
- Step 5: host_discovery(dmz) — 1.3365
- Step 6: pivot(jump01) — 2.4488
- Step 7: host_discovery(honeypot) — 0.5501
- Step 8: service_scan(honeypot) — 1.1409
- Step 9: host_discovery(internal) — 0.1759
- Step 10: stop — 0.7564

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
