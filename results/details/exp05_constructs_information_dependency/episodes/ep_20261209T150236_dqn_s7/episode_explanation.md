# Episode explanation: ep_20261209T150236_dqn_s7

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=1.00, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=1.00 at stop)

Information plateau steps (zero new facts on scan): [6, 7]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(ops) — 5.1981
- Step 4: pivot(bastion01) — 1.7822
- Step 5: service_scan(secure) — 0.3122
- Step 6: subnet_discovery(dmz) — 0.5536
- Step 7: service_scan(ops) — 0.3186
- Step 8: service_scan(secure) — 1.299
- Step 9: stop — 2.3674

## Oracle divergence

First divergence from validator oracle at step 6.
Oracle expected: Mission sufficient after two-unlock + pivot IDRF path.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.6667**
