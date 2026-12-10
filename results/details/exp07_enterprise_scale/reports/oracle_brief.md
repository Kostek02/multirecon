# Oracle brief: `apex_enterprise_v1`

**Scenario:** Apex Enterprise v1

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Enumerate dmz under large enterprise budget. | — | — | — |
| 2 | `pivot(host02)` | 2 | Pivot host02 to progress toward db subnet. | — | — | — |
| 3 | `service_scan(mgmt)` | 3 | Enumerate mgmt under large enterprise budget. | — | — | — |
| 4 | `service_scan(vpn)` | 3 | Enumerate vpn under large enterprise budget. | — | — | — |
| 5 | `pivot(host07)` | 2 | Pivot host07 to progress toward db subnet. | — | — | — |
| 6 | `service_scan(server)` | 3 | Enumerate server under large enterprise budget. | — | — | — |
| 7 | `service_scan(user)` | 3 | Enumerate user under large enterprise budget. | — | — | — |
| 8 | `pivot(host24)` | 2 | Pivot host24 to progress toward db subnet. | — | — | — |
| 9 | `service_scan(db)` | 3 | Enumerate db under large enterprise budget. | — | — | — |
| 10 | `stop` | 0 | Critical db subnet reached. | — | — | — |

## Stop justification

Large enterprise oracle path complete.

