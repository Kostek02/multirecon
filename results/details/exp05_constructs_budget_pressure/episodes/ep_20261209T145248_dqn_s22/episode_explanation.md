# Episode explanation: ep_20261209T145248_dqn_s22

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.50, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [3, 4]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 4.831
- Step 3: service_scan(dmz) — 3.5882
- Step 4: service_scan(dmz) — 3.4714
- Step 5: host_discovery(internal) — 0.8401
- Step 6: stop — 1.0442

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
