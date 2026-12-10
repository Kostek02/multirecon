# Episode explanation: ep_20261209T145514_dqn_s78

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.60 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.9405
- Step 3: host_discovery(dmz) — 1.3786
- Step 4: pivot(jump01) — 2.5997
- Step 5: host_discovery(honeypot) — 0.3108
- Step 6: service_scan(honeypot) — 0.7239
- Step 7: host_discovery(internal) — 0.8923
- Step 8: stop — 0.0311

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
