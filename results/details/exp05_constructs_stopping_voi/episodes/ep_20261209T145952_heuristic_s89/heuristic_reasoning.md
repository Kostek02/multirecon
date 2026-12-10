# Heuristic trace: ep_20261209T145952_heuristic_s89

| Step | Action | Rule | Catalogue % | Failed rules |
| ---- | ------ | ---- | ----------- | ------------ |
| 1 | `host_discovery(dmz)` | R4 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 2 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 3 | `pivot(jump01)` | R2 | 0.5 | R1(catalogue_satisfied), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 4 | `host_discovery(internal)` | R4 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 5 | `service_scan(internal)` | R3 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 6 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 7 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 8 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 9 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 10 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 11 | `host_discovery(dmz)` | R7 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
