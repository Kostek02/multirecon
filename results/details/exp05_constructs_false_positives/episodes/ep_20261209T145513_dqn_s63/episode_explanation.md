# Episode explanation: ep_20261209T145513_dqn_s63

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.60 at stop)

Information plateau steps (zero new facts on scan): [7]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.9405
- Step 3: host_discovery(dmz) — 1.3786
- Step 4: pivot(jump01) — 2.5997
- Step 5: host_discovery(honeypot) — 0.3108
- Step 6: service_scan(honeypot) — 0.7239
- Step 7: host_discovery(internal) — 0.8923
- Step 8: host_discovery(internal) — 0.4892
- Step 9: stop — 0.3833

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
