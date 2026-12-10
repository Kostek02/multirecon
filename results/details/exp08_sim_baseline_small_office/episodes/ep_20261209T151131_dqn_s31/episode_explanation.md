# Episode explanation: ep_20261209T151131_dqn_s31

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [1]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: service_scan(dmz) — 1.9015
- Step 3: pivot(jump01) — 7.2577
- Step 4: service_scan(user_lan) — 2.2368
- Step 5: pivot(files01) — 5.3206
- Step 6: service_scan(server_lan) — 1.7569
- Step 7: stop — 3.1309

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
