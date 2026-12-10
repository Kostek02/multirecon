# Episode explanation: ep_20261209T150936_dqn_s44

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: service_scan(dmz) — 0.0576
- Step 3: pivot(jump01) — 5.6981
- Step 4: host_discovery(internal) — 0.4341
- Step 5: host_discovery(internal) — 0.3772
- Step 6: stop — 1.5308

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
