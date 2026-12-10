# Episode explanation: ep_20261209T151138_dqn_s97

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.88 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 7.027
- Step 3: service_scan(user_lan) — 2.213
- Step 4: pivot(files01) — 2.2799
- Step 5: host_discovery(user_lan) — 0.7779
- Step 6: service_scan(server_lan) — 1.8672
- Step 7: stop — 2.6164

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
