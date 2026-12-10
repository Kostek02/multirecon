# Tiny Office (`tiny_office`)

Validation-tier benchmark package (D015). Pipeline sanity-check; recon vs no-recon.

## Package contents

| Path | Purpose |
| ---- | ------- |
| `scenario.yaml` | Canonical specification |
| `docker-compose.yml` | Docker cyber range |
| `fixtures/` | Offline Nmap XML + provenance manifest |
| `generated/` | Auto-generated reports (optional commit) |

## Commands

```bash
mrf-reset tiny_office
mrf-benchmark validate tiny_office
mrf-benchmark validate tiny_office --live   # preflight: Docker health + Nmap probe
describe-scenario tiny_office
pytest -m docker tests/integration/test_docker_lifecycle.py
pytest -m "docker and live" tests/integration/test_live_range_probe.py
```

Before live experiments (`backend_mode: live`), complete the checklist in `docs/implementation_details.md` and ensure `--live` validation passes.

Instance truth: run `describe-scenario tiny_office` — do not duplicate tables here.
