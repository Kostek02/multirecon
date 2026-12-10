# Episode explanation: ep_20261209T150245_dqn_s62

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 7.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(dmz) — 0.222
- Step 4: host_discovery(corp) — 1.085
- Step 5: service_scan(ops) — 4.134
- Step 6: pivot(bastion01) — 3.2535
- Step 7: service_scan(secure) — 1.3941
- Step 8: service_scan(ops) — 2.2663
- Step 9: host_discovery(dmz) — 0.2408
- Step 10: service_scan(corp) — 0.019
- Step 11: stop — 3.6513

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
