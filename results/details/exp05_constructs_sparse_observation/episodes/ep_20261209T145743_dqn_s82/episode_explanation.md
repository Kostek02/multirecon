# Episode explanation: ep_20261209T145743_dqn_s82

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.50, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [3, 4]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 1.8336
- Step 3: service_scan(dmz) — 0.7387
- Step 4: service_scan(dmz) — 0.3914
- Step 5: host_discovery(internal) — 0.2605
- Step 6: stop — 1.765

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
