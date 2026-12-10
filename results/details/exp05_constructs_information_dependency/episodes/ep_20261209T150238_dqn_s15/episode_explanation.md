# Episode explanation: ep_20261209T150238_dqn_s15

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 10.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [7]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.3167
- Step 3: service_scan(corp) — 5.8583
- Step 4: service_scan(ops) — 2.7045
- Step 5: service_scan(ops) — 2.2446
- Step 6: pivot(bastion01) — 3.4774
- Step 7: service_scan(dmz) — 0.1006
- Step 8: service_scan(secure) — 1.8121
- Step 9: service_scan(dmz) — 1.7744
- Step 10: service_scan(secure) — 4.931
- Step 11: stop — 4.0322

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
