# Episode explanation: ep_20261209T150009_dqn_s54

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [4, 6]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 8.5989
- Step 3: subnet_discovery(internal) — 0.3175
- Step 4: host_discovery(internal) — 2.1492
- Step 5: host_discovery(internal) — 2.0488
- Step 6: host_discovery(internal) — 0.0114
- Step 7: stop — 0.2031

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan reveals critical db01 mysql — mission objective satisfied.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
