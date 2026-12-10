# Episode explanation: ep_20261209T150249_dqn_s89

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 11 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [9]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 1.7713
- Step 3: host_discovery(dmz) — 0.7489
- Step 4: service_scan(corp) — 6.7485
- Step 5: service_scan(ops) — 5.451
- Step 6: pivot(bastion01) — 1.512
- Step 7: service_scan(dmz) — 1.7161
- Step 8: service_scan(secure) — 2.0581
- Step 9: service_scan(ops) — 1.2055
- Step 10: service_scan(ops) — 1.4113
- Step 11: stop — 3.6867

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5455**
