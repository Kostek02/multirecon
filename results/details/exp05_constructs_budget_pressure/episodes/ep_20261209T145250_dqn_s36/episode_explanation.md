# Episode explanation: ep_20261209T145250_dqn_s36

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: service_scan(dmz) — 6.3215
- Step 3: pivot(jump01) — 9.3268
- Step 4: subnet_discovery(internal) — 0.3151
- Step 5: stop — 0.5065

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
