# Episode explanation: ep_20261209T150251_human_s1

- **Strategy:** oracle (scripted validator path)
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.94, reason=stop).
Critical asset first reached at step 5.

## Stopping

stop (service=0.94 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — oracle step 1
- Step 2: service_scan(corp) — oracle step 2
- Step 3: service_scan(ops) — oracle step 3
- Step 4: pivot(bastion01) — oracle step 4
- Step 5: service_scan(secure) — oracle step 5
- Step 6: stop — oracle step 6

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **True**
- Oracle alignment score: **1.0**
