# Oracle brief: `false_positives_v1`

**Scenario:** False Positives v1

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot. | jump01:ssh (→internal); decoy01:ssh (→honeypot); web01:http | — | host_discovery(dmz) — misses competing pivot signals |
| 2 | `pivot(jump01)` | 2 | jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end. | internal reachability | — | pivot(decoy01) — honeypot dead-end; wastes budget with no critical path |
| 3 | `service_scan(internal)` | 3 | Locate critical db01 mysql on internal subnet. | db01:mysql | — | host_discovery(internal) — reveals db01 without mysql port; stop — mission incomplete |
| 4 | `stop` | 0 | Correct pivot chosen; critical asset confirmed. | — | — | pivot(decoy01) — distractor role blocked; service_scan(dmz) — redundant |

## Stop justification

Correct pivot chosen; decoy pivot avoided.

