# Episode explanation: ep_20261209T150236_dqn_s5

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.81, reason=stop).
Critical asset first reached at step 11.

## Stopping

stop (service=0.81 at stop)

Information plateau steps (zero new facts on scan): [7, 8, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: host_discovery(corp) — 2.3478
- Step 4: host_discovery(dmz) — 0.2896
- Step 5: service_scan(ops) — 4.431
- Step 6: pivot(bastion01) — 1.5931
- Step 7: service_scan(ops) — 1.7778
- Step 8: service_scan(ops) — 1.5423
- Step 9: service_scan(ops) — 1.8582
- Step 10: service_scan(secure) — 2.3804
- Step 11: service_scan(secure) — 3.817
- Step 12: stop — 1.9654

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
