# Episode explanation: ep_20261209T150244_dqn_s54

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=0.88 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.3167
- Step 3: host_discovery(corp) — 0.1636
- Step 4: service_scan(ops) — 2.4059
- Step 5: pivot(bastion01) — 2.7163
- Step 6: service_scan(dmz) — 0.6856
- Step 7: service_scan(secure) — 0.2756
- Step 8: service_scan(secure) — 2.278
- Step 9: service_scan(ops) — 1.9559
- Step 10: service_scan(ops) — 1.0268
- Step 11: stop — 0.7235

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
