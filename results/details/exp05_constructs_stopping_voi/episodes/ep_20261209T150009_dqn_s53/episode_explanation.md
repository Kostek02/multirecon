# Episode explanation: ep_20261209T150009_dqn_s53

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.60, reason=stop).
Critical asset first reached at step 4.

## Stopping

stop (service=0.60 at stop)

Information plateau steps (zero new facts on scan): [6, 7, 8, 9, 10, 11]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 2.2723
- Step 3: host_discovery(dmz) — 0.3927
- Step 4: host_discovery(internal) — 1.2917
- Step 5: subnet_discovery(internal) — 2.0227
- Step 6: host_discovery(internal) — 0.5409
- Step 7: host_discovery(internal) — 0.5887
- Step 8: host_discovery(internal) — 0.5587
- Step 9: host_discovery(internal) — 0.4289
- Step 10: host_discovery(internal) — 0.2856
- Step 11: host_discovery(internal) — 0.0376
- Step 12: stop — 0.1515

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan reveals critical db01 mysql — mission objective satisfied.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
