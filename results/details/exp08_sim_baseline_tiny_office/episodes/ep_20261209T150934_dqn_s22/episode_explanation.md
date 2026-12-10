# Episode explanation: ep_20261209T150934_dqn_s22

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [5]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: pivot(jump01) — 3.3381
- Step 3: service_scan(internal) — 0.6808
- Step 4: service_scan(dmz) — 2.6822
- Step 5: service_scan(dmz) — 3.4427
- Step 6: service_scan(dmz) — 3.6213
- Step 7: service_scan(dmz) — 2.5707
- Step 8: stop — 2.9745

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
