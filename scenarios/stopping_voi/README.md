# Stopping VoI (`stopping_voi`)

Validation-tier micro-scenario: stop after critical mysql vs continue for ftp catalogue (heuristic R1).

## Acceptance spec

| Metric | Expected spread |
| ------ | ---------------- |
| `steps_after_critical` | oracle ≈ 0, heuristic ≥ 2 |
| `step_count` | oracle 4, heuristic > 4 |
| `critical_coverage` | all except no_recon = 1.0 |

```bash
mrf-benchmark validate stopping_voi
describe-oracle stopping_voi
mrf-run campaign experiments/stopping_voi_matrix.yaml
```
