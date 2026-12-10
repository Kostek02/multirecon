# Episode explanation: ep_20261209T145255_dqn_s83

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.75 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 3.6046
- Step 3: service_scan(dmz) — 0.8215
- Step 4: subnet_discovery(internal) — 0.3003
- Step 5: stop — 0.0737

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
