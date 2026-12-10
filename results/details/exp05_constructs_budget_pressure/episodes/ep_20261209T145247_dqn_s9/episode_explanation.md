# Episode explanation: ep_20261209T145247_dqn_s9

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 5.1237
- Step 3: service_scan(dmz) — 3.3177
- Step 4: subnet_discovery(internal) — 0.2642
- Step 5: host_discovery(internal) — 0.0975
- Step 6: host_discovery(internal) — 0.1024
- Step 7: stop — 0.2617

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
