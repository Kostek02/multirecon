# Episode explanation: ep_20261209T150010_dqn_s64

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 3.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 2.8777
- Step 2: pivot(jump01) — 3.3643
- Step 3: service_scan(internal) — 0.5431
- Step 4: subnet_discovery(internal) — 0.9979
- Step 5: service_scan(dmz) — 2.9737
- Step 6: stop — 2.1036

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Critical asset discovered; continued enumeration has diminishing VoI.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
