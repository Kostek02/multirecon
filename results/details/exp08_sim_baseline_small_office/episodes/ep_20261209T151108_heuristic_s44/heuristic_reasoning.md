# Heuristic trace: ep_20261209T151108_heuristic_s44

| Step | Action | Rule | Catalogue % | Failed rules |
| ---- | ------ | ---- | ----------- | ------------ |
| 1 | `host_discovery(dmz)` | R4 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 2 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 3 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 4 | `host_discovery(dmz)` | R7 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 5 | `pivot(jump01)` | R2 | 0.5 | R1(catalogue_satisfied), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 6 | `service_scan(dmz)` | R3 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 7 | `service_scan(dmz)` | R3 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 8 | `host_discovery(user_lan)` | R4 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 9 | `pivot(files01)` | R2 | 0.75 | R1(catalogue_satisfied), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 10 | `service_scan(user_lan)` | R3 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 11 | `host_discovery(server_lan)` | R4 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 12 | `service_scan(server_lan)` | R3 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 13 | `stop()` | R1 | 1.0 | R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
