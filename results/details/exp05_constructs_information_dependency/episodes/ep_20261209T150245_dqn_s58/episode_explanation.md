# Episode explanation: ep_20261209T150245_dqn_s58

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.88 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: host_discovery(corp) — 1.8225
- Step 4: service_scan(ops) — 1.6691
- Step 5: pivot(bastion01) — 0.6522
- Step 6: service_scan(secure) — 0.6581
- Step 7: service_scan(dmz) — 1.6342
- Step 8: service_scan(secure) — 3.6388
- Step 9: stop — 0.3753

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
