# Episode explanation: ep_20261209T150246_dqn_s70

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 6.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.3167
- Step 3: service_scan(ops) — 1.4866
- Step 4: pivot(bastion01) — 1.4275
- Step 5: service_scan(dmz) — 1.3173
- Step 6: service_scan(secure) — 0.7366
- Step 7: service_scan(secure) — 1.9086
- Step 8: stop — 1.729

## Oracle divergence

First divergence from validator oracle at step 5.
Oracle expected: Discover critical db01 mysql on secure tier.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
