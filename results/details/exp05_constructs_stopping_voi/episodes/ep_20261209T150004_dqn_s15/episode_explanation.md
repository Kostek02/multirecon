# Episode explanation: ep_20261209T150004_dqn_s15

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.80, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.80 at stop)

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 8.5989
- Step 3: subnet_discovery(internal) — 0.3175
- Step 4: subnet_discovery(internal) — 0.6084
- Step 5: host_discovery(internal) — 1.973
- Step 6: stop — 0.1391

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan reveals critical db01 mysql — mission objective satisfied.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
