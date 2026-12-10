# Scan tradeoff (`scan_tradeoff`)

Validation-tier micro-scenario: `host_discovery` vs `service_scan` under budget 12.

## Acceptance spec

| Metric | Expected spread |
| ------ | ---------------- |
| `step_count` | HD-first oracle 4 vs SS-first ≥ 4 |
| `scan_count` | heuristic may exceed oracle |

```bash
describe-oracle scan_tradeoff
mrf-run campaign experiments/scan_tradeoff_matrix.yaml
```
