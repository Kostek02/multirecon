# Episode explanation: ep_20261209T150243_dqn_s48

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.3167
- Step 3: host_discovery(corp) — 1.8733
- Step 4: service_scan(ops) — 1.2535
- Step 5: pivot(bastion01) — 3.2598
- Step 6: service_scan(secure) — 1.4291
- Step 7: host_discovery(corp) — 2.0104
- Step 8: service_scan(dmz) — 0.3662
- Step 9: host_discovery(dmz) — 0.1586
- Step 10: stop — 0.292

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6**
