# Episode explanation: ep_20261209T150934_dqn_s23

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: host_discovery(dmz) — 0.3694
- Step 3: pivot(jump01) — 3.4434
- Step 4: service_scan(internal) — 0.675
- Step 5: service_scan(dmz) — 2.7096
- Step 6: stop — 1.8027

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
