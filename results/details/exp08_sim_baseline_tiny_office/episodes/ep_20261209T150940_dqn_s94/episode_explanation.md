# Episode explanation: ep_20261209T150940_dqn_s94

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3, 4, 5, 6]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: pivot(jump01) — 3.3381
- Step 3: service_scan(internal) — 0.6808
- Step 4: service_scan(internal) — 0.6723
- Step 5: service_scan(internal) — 0.6638
- Step 6: service_scan(internal) — 0.6438
- Step 7: service_scan(internal) — 0.6226
- Step 8: service_scan(dmz) — 3.2316
- Step 9: stop — 2.9925

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4444**
