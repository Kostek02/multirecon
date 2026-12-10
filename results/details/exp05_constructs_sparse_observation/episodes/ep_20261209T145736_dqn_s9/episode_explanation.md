# Episode explanation: ep_20261209T145736_dqn_s9

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.50, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 2.3928
- Step 3: service_scan(dmz) — 0.2329
- Step 4: host_discovery(internal) — 0.9782
- Step 5: stop — 1.1443

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
