# Episode explanation: ep_20261209T151134_dqn_s52

- **Strategy:** dqn
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.88 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 1.8962
- Step 2: pivot(jump01) — 5.7676
- Step 3: service_scan(user_lan) — 2.3221
- Step 4: pivot(files01) — 3.893
- Step 5: host_discovery(dmz) — 1.4678
- Step 6: host_discovery(user_lan) — 1.4226
- Step 7: service_scan(server_lan) — 1.2684
- Step 8: service_scan(dmz) — 1.7546
- Step 9: stop — 2.5515

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Service scan server_lan to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
