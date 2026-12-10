# Episode explanation: ep_20261209T150239_dqn_s26

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 5.1981
- Step 4: pivot(bastion01) — 1.1636
- Step 5: service_scan(secure) — 0.7974
- Step 6: service_scan(ops) — 0.1686
- Step 7: service_scan(secure) — 0.8834
- Step 8: stop — 1.729

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
