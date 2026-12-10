# Episode explanation: ep_20261209T145742_dqn_s68

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.50, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.50 at stop)

Information plateau steps (zero new facts on scan): [1, 4, 5]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: service_scan(dmz) — 1.9585
- Step 3: pivot(jump01) — 2.7568
- Step 4: service_scan(dmz) — 0.3914
- Step 5: host_discovery(internal) — 0.2605
- Step 6: host_discovery(internal) — 0.5453
- Step 7: stop — 1.748

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
