# Episode explanation: ep_20261209T145744_human_s1

- **Strategy:** oracle (scripted validator path)
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 2 steps (critical=0.00, service=0.25, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.25 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — oracle step 1
- Step 2: pivot(jump01) — oracle step 2
- Step 3: service_scan(internal) — oracle step 3
- Step 4: stop — oracle step 4

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **False**
- Oracle alignment score: **1.0**
