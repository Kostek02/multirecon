# Oracle brief: `sparse_observation_v1`

**Scenario:** Sparse Observation v1

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Service scan dmz to enumerate hosts and services on reachable subnet. | — | — | host_discovery(dmz) — SS-first path (reachability) |
| 2 | `pivot(jump01)` | 2 | Pivot via jump01 to unlock internal. | reachability: internal | — | — |
| 3 | `service_scan(internal)` | 3 | Service scan internal to enumerate hosts and services on reachable subnet. | — | — | host_discovery(internal) — SS-first path (reachability) |
| 4 | `stop` | 0 | Reachability oracle complete — all subnets scanned, critical path traversed. | — | — | — |

## Stop justification

No further pivots; ground-truth path exhausted.

