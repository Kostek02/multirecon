# Episode explanation: ep_20261209T150241_dqn_s32

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=0.94 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(dmz) — 0.2749
- Step 4: service_scan(ops) — 2.7839
- Step 5: pivot(bastion01) — 0.073
- Step 6: host_discovery(corp) — 0.1291
- Step 7: service_scan(secure) — 0.0969
- Step 8: service_scan(ops) — 2.7261
- Step 9: service_scan(secure) — 1.8104
- Step 10: service_scan(secure) — 1.8584
- Step 11: stop — 1.3195

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
