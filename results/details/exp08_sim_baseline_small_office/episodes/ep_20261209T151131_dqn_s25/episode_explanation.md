# Episode explanation: ep_20261209T151131_dqn_s25

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: service_scan(dmz) — 3.4905
- Step 3: service_scan(dmz) — 2.2478
- Step 4: pivot(jump01) — 7.4884
- Step 5: service_scan(user_lan) — 2.2606
- Step 6: pivot(files01) — 5.3772
- Step 7: service_scan(server_lan) — 1.7511
- Step 8: stop — 3.108

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
