# Episode explanation: ep_20261209T150939_dqn_s84

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: service_scan(dmz) — 1.356
- Step 3: pivot(jump01) — 3.2997
- Step 4: host_discovery(internal) — 0.0435
- Step 5: host_discovery(internal) — 0.0521
- Step 6: service_scan(dmz) — 2.2048
- Step 7: stop — 2.1864

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
