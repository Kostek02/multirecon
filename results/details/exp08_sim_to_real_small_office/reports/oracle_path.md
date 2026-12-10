# Oracle brief: `small_office`

**Scenario:** Small Office

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Service scan dmz to enumerate hosts and services on reachable subnet. | — | — | host_discovery(dmz) — SS-first path (reachability) |
| 2 | `pivot(jump01)` | 2 | Pivot via jump01 to unlock user_lan. | reachability: user_lan | — | — |
| 3 | `service_scan(user_lan)` | 3 | Service scan user_lan to enumerate hosts and services on reachable subnet. | — | — | host_discovery(user_lan) — SS-first path (reachability) |
| 4 | `pivot(files01)` | 2 | Pivot via files01 to unlock server_lan. | reachability: server_lan | — | — |
| 5 | `service_scan(server_lan)` | 3 | Service scan server_lan to enumerate hosts and services on reachable subnet. | — | — | host_discovery(server_lan) — SS-first path (reachability) |
| 6 | `stop` | 0 | Reachability oracle complete — all subnets scanned, critical path traversed. | — | — | — |

## Stop justification

No further pivots; ground-truth path exhausted.

