# Episode explanation: ep_20261209T150938_dqn_s66

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [3, 4]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: pivot(jump01) — 3.3381
- Step 3: service_scan(internal) — 0.6808
- Step 4: service_scan(internal) — 0.6723
- Step 5: service_scan(internal) — 0.6638
- Step 6: service_scan(dmz) — 2.8992
- Step 7: stop — 2.6706

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
