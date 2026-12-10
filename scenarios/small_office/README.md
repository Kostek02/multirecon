# Small Office (`small_office`)

Training-tier benchmark package (D015). Primary MSc stretch target for strategy discrimination (H2–H5).

## Expected divergence (acceptance)

| Metric | heuristic vs q_learning vs oracle |
| ------ | -------------------------------- |
| `step_count` | should differ under budget pressure |
| `facts_per_action` | q_learning may match oracle offline |
| `steps_after_critical` | compare stopping behaviour |

```bash
mrf-reset small_office
describe-oracle small_office
mrf-run campaign experiments/campaigns/confirmatory/small_office_matrix_v1.yaml
```

## Package contents

| Path | Purpose |
| ---- | ------- |
| `scenario.yaml` | Canonical specification |
| `docker-compose.yml` | Docker cyber range |
| `fixtures/` | Live-captured Nmap XML + provenance manifest (`validated_live`) |

## Commands

```bash
mrf-reset small_office
mrf-benchmark validate small_office
mrf-benchmark validate small_office --live
describe-scenario small_office
```

Instance truth: run `describe-scenario small_office` — do not duplicate tables here.
