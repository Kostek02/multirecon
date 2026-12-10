# Oracle brief: `information_dependency_v2`

**Scenario:** Information Dependency v2

Reference decision narrative — compare strategies step-by-step against this path.

| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |
| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |
| 1 | `service_scan(dmz)` | 3 | Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet. | web01:http; env_file | corp; ops; secure; db01 | service_scan(corp) — corp not reachable without env_file; exhaustive dmz distractors first — wastes budget |
| 2 | `service_scan(corp)` | 3 | Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet. | app01:http; database_hostname | ops; secure; db01 | service_scan(ops) — ops not reachable without database_hostname; pivot — no pivot host yet; ops still gated |
| 3 | `service_scan(ops)` | 3 | Enumerate ops; bastion01 reveals ops_token required to pivot into secure. | bastion01:ssh; ops_token | secure; db01 | pivot(bastion01) before ops_token — information prerequisite; stop — critical still unreachable |
| 4 | `pivot(bastion01)` | 2 | ops_token satisfied; pivot bastion01 unlocks secure subnet. | secure subnet reachability | db01:mysql | pivot without ops_token — blocked |
| 5 | `service_scan(secure)` | 3 | Discover critical db01 mysql on secure tier. | db01:mysql | — | stop before confirming critical |
| 6 | `stop` | 0 | Mission sufficient after two-unlock + pivot IDRF path. | — | — | exhaustive secure distractors — wastes budget |

## Stop justification

Critical reached via chained knowledge gates; distractors skipped.

