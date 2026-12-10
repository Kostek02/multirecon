# Heuristic trace: ep_20261209T151346_heuristic_s70

| Step | Action | Rule | Catalogue % | Failed rules |
| ---- | ------ | ---- | ----------- | ------------ |
| 1 | `host_discovery(dmz)` | R4 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 2 | `pivot(host02)` | R2 | 0.0 | R1(catalogue_satisfied), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 3 | `service_scan(dmz)` | R3 | 0.0 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 4 | `host_discovery(mgmt)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 5 | `service_scan(mgmt)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 6 | `service_scan(mgmt)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 7 | `host_discovery(vpn)` | R4 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R5(service_scan_retry), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 8 | `service_scan(vpn)` | R3 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R4(host_discovery_empty_subnet), R6(budget_pressure_host_discovery), R7(fallback_or_stop) |
| 9 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 10 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 11 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 12 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 13 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 14 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 15 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 16 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 17 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 18 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 19 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 20 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 21 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 22 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 23 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 24 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 25 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 26 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 27 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 28 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 29 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 30 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 31 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 32 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 33 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 34 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 35 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
| 36 | `host_discovery(dmz)` | R7 | 0.6667 | R1(catalogue_satisfied), R2(pivot_unlocks_subnet), R3(service_scan_not_under_pressure), R4(host_discovery_empty_subnet), R5(service_scan_retry), R6(budget_pressure_host_discovery) |
