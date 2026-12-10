# Episode explanation: ep_20261209T145741_dqn_s60

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.50, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [2]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 0.5433
- Step 3: service_scan(dmz) — 0.4252
- Step 4: pivot(jump01) — 4.6492
- Step 5: host_discovery(internal) — 1.0122
- Step 6: stop — 1.5899

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
