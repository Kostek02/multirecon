# Evaluation freeze — 10 experiments

**Offline eval n=100** · **Live Docker H8 n=30** · Protocol `experiments/protocols/confirmatory_v3_0_0.yaml`  
Friendly labels: [`NAMES.md`](NAMES.md) · Operator guide: [`docs/CONFIGURATION.md`](../../docs/CONFIGURATION.md)

| # | Campaign path | Scenario | RQ/H | n |
|---|---|---|---|---|
| 1 | `EXP01_Reconnaissance_Foundations/campaign.yaml` | `tiny_office` | RQ1/H1 | 100 |
| 2 | `EXP05_…/budget_pressure_v1.yaml` | `budget_pressure_v1` | RQ2/H2 | 100 |
| 3 | `EXP05_…/false_positives_v1.yaml` | `false_positives_v1` | RQ2/H2 | 100 |
| 4 | `EXP05_…/sparse_observation_v1.yaml` | `sparse_observation_v1` | RQ2/H2 | 100 |
| 5 | `EXP05_…/stopping_voi.yaml` | `stopping_voi` | RQ2/H2+H5 | 100 |
| 6 | `EXP05_…/information_dependency_v2.yaml` | `information_dependency_v2` | RQ2/H2+H7 | 100 |
| 7 | `EXP04_…/deep_chain_v1_obs_v1.yaml` | `deep_chain_v1` + compact encoder | RQ3/H4 | 100 |
| 8 | `EXP04_…/deep_chain_v1_obs_v2.yaml` | `deep_chain_v1` + structured encoder | RQ3/H4 | 100 |
| 9a | `EXP08_…/sim_baseline_{tiny,small}_office.yaml` | tiny+small offline | RQ4/H8 | 100 |
| 9b | `EXP08_…/{tiny,small}_office.yaml` | tiny+small **live Docker** | RQ4/H8 | **30** |
| 10 | `EXP07_Enterprise_Scale/campaign.yaml` | `apex_enterprise_v1` | RQ5 | 100 |

## Checkpoint freeze

- IDRF v2 fixtures live-captured; SHA: `tests/fixtures/checkpoints/CHECKPOINT_SHA_MANIFEST.{json,md}`
- Confirmatory campaigns: `training.policy: never`

```bash
cd multirecon && source .venv/bin/activate
./mrf.sh verify-full
```

## Out of freeze

EXP02, EXP03, EXP06 (removed from this tree). Cross-topology transfer is out of scope.
