# Episode explanation: ep_20261209T150247_dqn_s80

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 8.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.2889
- Step 3: service_scan(dmz) — 0.5313
- Step 4: host_discovery(corp) — 1.085
- Step 5: service_scan(ops) — 2.7895
- Step 6: pivot(bastion01) — 3.879
- Step 7: service_scan(corp) — 1.7946
- Step 8: service_scan(secure) — 2.0814
- Step 9: stop — 2.1337

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
