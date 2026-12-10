# Heuristic trace: ep_20261209T151347_heuristic_s78

| Step | Action | Rule | Catalogue % | Failed rules |
| ---- | ------ | ---- | ----------- | ------------ |
| 1 | `host_discovery(dmz)` | R4 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 2 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 3 | `pivot(host02)` | R2 | 0.6667 | R1(catalogue_satisfied), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 4 | `host_discovery(mgmt)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 5 | `service_scan(mgmt)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 6 | `host_discovery(vpn)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 7 | `pivot(host07)` | R2 | 0.6667 | R1(catalogue_satisfied), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 8 | `service_scan(vpn)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 9 | `service_scan(vpn)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 10 | `host_discovery(server)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 11 | `host_discovery(server)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 12 | `pivot(host24)` | R2 | 0.6667 | R1(catalogue_satisfied), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 13 | `service_scan(server)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 14 | `service_scan(server)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 15 | `host_discovery(db)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 16 | `host_discovery(user)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R7(fallback_or_stop) |
| 17 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 18 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 19 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 20 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 21 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 22 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 23 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 24 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 25 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 26 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 27 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 28 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 29 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
| 30 | `host_discovery(db)` | R6 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R7(fallback_or_stop) |
