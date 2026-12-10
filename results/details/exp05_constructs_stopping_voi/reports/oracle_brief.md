# Oracle brief: `stopping_voi`

**Scenario:** Stopping VoI Lab

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Enumerate DMZ services to identify pivot-capable SSH on jump01. | web01:http; jump01:ssh; printer01:http (distractor) | internal subnet hosts; backup01:ftp | host_discovery(dmz) — cheaper but omits printer distractor signal; stop — critical asset not yet reachable |
| 2 | `pivot(jump01)` | 2 | jump01 is the sole pivot role host unlocking internal subnet. | internal subnet reachability | db01:mysql; backup01:ftp | pivot(decoy01) — distractor role blocked when pivot_requires_role |
| 3 | `service_scan(internal)` | 3 | Service scan reveals critical db01 mysql — mission objective satisfied. | db01:mysql | backup01:ftp (catalogue VoI) | host_discovery(internal) — reveals host without service catalogue; subnet_discovery(internal) — ftp enumeration optional post-critical |
| 4 | `stop` | 0 | Critical asset discovered; continued enumeration has diminishing VoI. | — | backup01:ftp unless subnet_discovery chosen | subnet_discovery(internal) — completes ftp catalogue at +2 cost; service_scan(dmz) — redundant |

## Stop justification

Critical coverage 1.0; stopping preserves budget vs catalogue completion.

