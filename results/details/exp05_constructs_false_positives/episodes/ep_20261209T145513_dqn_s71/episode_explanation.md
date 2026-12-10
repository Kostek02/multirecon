# Episode explanation: ep_20261209T145513_dqn_s71

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.80 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(jump01) — 0.9577
- Step 3: service_scan(dmz) — 0.4099
- Step 4: pivot(decoy01) — 8.9665
- Step 5: host_discovery(honeypot) — 0.0106
- Step 6: service_scan(honeypot) — 0.2421
- Step 7: host_discovery(internal) — 0.6318
- Step 8: stop — 0.0044

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
