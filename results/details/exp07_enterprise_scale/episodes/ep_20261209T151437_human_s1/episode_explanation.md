# Episode explanation: ep_20261209T151437_human_s1

- **Strategy:** oracle (scripted validator path)
- **Scenario:** apex_enterprise_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=0.75, service=1.00, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=1.00 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — oracle step 1
- Step 2: pivot(host02) — oracle step 2
- Step 3: service_scan(mgmt) — oracle step 3
- Step 4: service_scan(vpn) — oracle step 4
- Step 5: pivot(host07) — oracle step 5
- Step 6: service_scan(server) — oracle step 6
- Step 7: service_scan(user) — oracle step 7
- Step 8: pivot(host24) — oracle step 8
- Step 9: service_scan(db) — oracle step 9
- Step 10: stop — oracle step 10

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **True**
- Oracle alignment score: **1.0**
