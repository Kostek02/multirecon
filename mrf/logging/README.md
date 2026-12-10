# Logging

Runtime artefacts under `logs/` — structured JSON / JSONL only.

```text
logs/
├── episodes/{episode_id}/
└── experiments/{experiment_id}/
    ├── experiment.json, summary.json, summary.csv
    ├── analysis_{metric}.json
    └── episodes/{episode_id}/
        ├── manifest.json       # identity + provenance
        ├── events.jsonl        # source of truth
        ├── replay.json, metrics.json
        └── scans/step_NNNN.xml
```

Export commands write tables/figures to `results/`, not here.

**`events.jsonl` is authoritative.** Metrics and summaries are derived and regenerable (`mrf-run metrics`, `mrf-analyse`). If a summary disagrees with events, trust the events file.
