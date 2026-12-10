# Episode explanation: ep_20261209T150243_dqn_s49

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 5.1981
- Step 4: pivot(bastion01) — 1.7822
- Step 5: service_scan(secure) — 0.3122
- Step 6: host_discovery(corp) — 0.5416
- Step 7: service_scan(secure) — 0.0684
- Step 8: stop — 1.2618

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **True**
- Oracle alignment score: **0.75**
