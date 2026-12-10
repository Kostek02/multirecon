# Episode explanation: ep_20261209T150248_dqn_s83

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 15 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [8, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(dmz) — 11.4578
- Step 3: service_scan(corp) — 3.8382
- Step 4: service_scan(ops) — 7.9548
- Step 5: pivot(bastion01) — 5.7419
- Step 6: service_scan(secure) — 1.8865
- Step 7: service_scan(secure) — 5.7843
- Step 8: host_discovery(dmz) — 0.4641
- Step 9: host_discovery(dmz) — 0.5763
- Step 10: host_discovery(dmz) — 0.8871
- Step 11: host_discovery(dmz) — 1.1484
- Step 12: host_discovery(dmz) — 0.7141
- Step 13: host_discovery(dmz) — 0.047
- Step 14: host_discovery(corp) — 0.2209
- Step 15: stop — 1.7869

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4**
