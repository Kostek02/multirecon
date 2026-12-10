# Scenarios

Each benchmark is a self-contained package under `scenarios/{id}/`: YAML, Docker compose (when deployable), offline Nmap fixtures, and a short README.

## Package layout

```text
scenarios/{id}/
├── scenario.yaml           # canonical spec
├── docker-compose.yml      # if deployable
├── fixtures/
│   ├── *.xml               # offline scan fixtures
│   └── manifest.json       # capture provenance
└── README.md
```

Required YAML blocks include `benchmark`, `deployment`, `fixtures.map`, `ground_truth`, `hosts`, and `critical_assets`.

## Scenarios in this tree

Core labs used across the confirmatory programme include `tiny_office`, `small_office`, `pivot_ambiguity`, `scan_tradeoff`, and `stopping_voi`, plus further construct / scale packages (`budget_pressure_v1`, `deep_chain_v1`, `apex_enterprise_v1`, and others under this directory).

## Commands

```bash
mrf-reset {id}
mrf-benchmark validate {id}
mrf-benchmark capture-fixtures {id}   # needs nmap + live range
mrf-benchmark validate {id} --live    # when claiming validated_live
```

## Authoring a new scenario

1. Copy `scenarios/tiny_office/` → `scenarios/{new_id}/`
2. Edit `scenario.yaml` and `docker-compose.yml` (non-conflicting networks; build contexts under `prototype/docker`)
3. Capture fixtures: `mrf-benchmark capture-fixtures {id}`
4. Validate: `mrf-benchmark validate {id}`

Oracle / reachability checks come from `mrf-benchmark validate`. Prefer `scenario.yaml` + fixtures over duplicating host tables in hand-written docs.
