# Pivot ambiguity (`pivot_ambiguity`)

Validation-tier micro-scenario: disambiguate `jump01` (pivot) from `decoy01` (SSH distractor).

## Acceptance spec

| Metric | Expected spread |
| ------ | ---------------- |
| `step_count` | heuristic ≥ oracle when decoy scanned |
| `critical_coverage` | 1.0 for successful strategies |

```bash
describe-oracle pivot_ambiguity
mrf-run campaign experiments/pivot_ambiguity_matrix.yaml
```
