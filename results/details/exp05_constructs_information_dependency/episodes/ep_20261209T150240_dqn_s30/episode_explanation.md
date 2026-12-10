# Episode explanation: ep_20261209T150240_dqn_s30

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.88, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=0.88 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: host_discovery(corp) — 2.8891
- Step 4: service_scan(ops) — 3.2649
- Step 5: pivot(bastion01) — 0.3065
- Step 6: service_scan(secure) — 0.3685
- Step 7: stop — 0.4274

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **True**
- Oracle alignment score: **0.8571**
