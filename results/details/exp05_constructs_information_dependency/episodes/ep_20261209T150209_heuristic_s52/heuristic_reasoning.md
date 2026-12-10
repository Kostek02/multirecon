# Heuristic trace: ep_20261209T150209_heuristic_s52

| Step | Action | Rule | Catalogue % | Failed rules |
| ---- | ------ | ---- | ----------- | ------------ |
| 1 | `host_discovery(dmz)` | R4 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 2 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 3 | `service_scan(dmz)` | R3 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 4 | `host_discovery(corp)` | R4 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 5 | `service_scan(corp)` | R3 | 0.5 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 6 | `service_scan(corp)` | R3 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 7 | `host_discovery(ops)` | R4 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 8 | `service_scan(ops)` | R3 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 9 | `pivot(bastion01)` | R2 | 0.75 | R1(catalogue_satisfied), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 10 | `host_discovery(secure)` | R4 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 11 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 12 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 13 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 14 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 15 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 16 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 17 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 18 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 19 | `host_discovery(secure)` | R6 | 0.75 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
