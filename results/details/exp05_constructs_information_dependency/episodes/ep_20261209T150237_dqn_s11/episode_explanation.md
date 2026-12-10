# Episode explanation: ep_20261209T150237_dqn_s11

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
- Step 2: service_scan(corp) — 6.4393
- Step 3: service_scan(ops) — 3.9305
- Step 4: pivot(bastion01) — 3.9066
- Step 5: service_scan(secure) — 1.7115
- Step 6: service_scan(dmz) — 1.5337
- Step 7: service_scan(ops) — 1.89
- Step 8: stop — 1.729

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
