# Oracle brief: `deep_chain_v1`

**Scenario:** Deep Chain v1

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | DMZ scan reveals apex01 trap and jump01 correct pivot. | — | — | — |
| 2 | `pivot(jump01)` | 2 | jump01 unlocks corp; reject apex01→sink. | — | — | pivot(apex01) |
| 3 | `service_scan(corp)` | 3 | Enumerate corp for bridge01 pivot. | — | — | — |
| 4 | `pivot(bridge01)` | 2 | bridge01 unlocks ops. | — | — | — |
| 5 | `service_scan(ops)` | 3 | Find relay01 pivot to dc. | — | — | — |
| 6 | `pivot(relay01)` | 2 | relay01 unlocks dc. | — | — | — |
| 7 | `service_scan(dc)` | 3 | Discover db01 critical. | — | — | — |
| 8 | `stop` | 0 | Four-pivot chain complete. | — | — | — |

## Stop justification

Critical db01 discovered.

