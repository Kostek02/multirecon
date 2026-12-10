# Episode explanation: ep_20261209T182413_dqn_s20

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Backend:** live

## Summary

Episode ended after 9 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [5, 6, 7, 8]

## Decision highlights

- Step 1: host_discovery(dmz) — 0.3625
- Step 2: pivot(jump01) — 2.4255
- Step 3: host_discovery(internal) — 0.0371
- Step 4: service_scan(dmz) — 2.9355
- Step 5: subnet_discovery(internal) — 0.6076
- Step 6: subnet_discovery(internal) — 0.5861
- Step 7: subnet_discovery(internal) — 0.5519
- Step 8: subnet_discovery(internal) — 0.358
- Step 9: stop — 0.1298

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Service scan dmz to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
