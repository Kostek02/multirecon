# Episode explanation: ep_20261209T145252_dqn_s57

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 6.4487
- Step 3: service_scan(internal) — 0.9579
- Step 4: subnet_discovery(internal) — 0.3151
- Step 5: stop — 0.5065

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
