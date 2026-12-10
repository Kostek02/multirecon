# Episode explanation: ep_20261209T145516_dqn_s93

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 1.941
- Step 3: pivot(jump01) — 4.4796
- Step 4: host_discovery(internal) — 0.1786
- Step 5: host_discovery(honeypot) — 0.7404
- Step 6: service_scan(honeypot) — 0.1328
- Step 7: service_scan(honeypot) — 0.3248
- Step 8: stop — 0.0044

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
