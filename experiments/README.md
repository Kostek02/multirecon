# Experiments

YAML configs for the confirmatory programme, smoke checks, training, and protocols.

## Layout

```
experiments/
  dissertation/                 # EXP01–EXP08 campaign configs
  campaigns/smoke/              # offline framework smoke test
  protocols/                    # confirmatory_v3_0_0.yaml (+ older pins)
  training/                     # Q-Learning / DQN training YAMLs
  scenario_sha_registry.yaml    # frozen scenario hashes
```

## Confirmatory programme

Run campaigns from `experiments/dissertation/`:

```bash
mrf-run campaign experiments/dissertation/EXP01_Reconnaissance_Foundations/campaign.yaml
```

Protocol pin: `experiments/protocols/confirmatory_v3_0_0.yaml`.

## Smoke test

| File | Purpose |
| ---- | ------- |
| `campaigns/smoke/tiny_office_smoke.yaml` | Four-strategy offline gate (`multirecon --verify-full`) |

## Training

```bash
mrf-train experiments/training/{scenario}_qlearning.yaml
```

Eval checkpoints used in campaigns are committed under `tests/fixtures/checkpoints/`.
