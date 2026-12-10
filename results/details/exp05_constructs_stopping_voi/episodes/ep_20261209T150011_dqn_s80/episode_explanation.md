# Episode explanation: ep_20261209T150011_dqn_s80

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [4]

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 1.3744
- Step 3: service_scan(internal) — 0.5706
- Step 4: subnet_discovery(internal) — 0.1658
- Step 5: subnet_discovery(internal) — 0.3962
- Step 6: service_scan(dmz) — 3.1703
- Step 7: stop — 2.0959

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Critical asset discovered; continued enumeration has diminishing VoI.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
