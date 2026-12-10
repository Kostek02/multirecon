# Architecture

Short overview of how MultiRecon (MRF) is put together. Reconnaissance strategy is the independent variable; everything else is shared.

## Packages

| Package | Role |
| ------- | ---- |
| `scenarios/` | Benchmark data — YAML, compose, fixtures |
| `envs/` | MDP kernel (step, state, reward, parse) |
| `strategy/` | Policies only |
| `mrf/` | Orchestration, logging, evaluation, CLI |
| `experiments/` | Campaign and training configs |
| `docs/` | Operator `CONFIGURATION.md` + architecture / strategies notes |
| `results/details/` | Confirmatory research-run archive |
| `results/report/` | Locked claim pack (STATS, figures) |
| `prototype/` | Shared Docker image build contexts |

Strategies never talk to Docker or Nmap directly. They pick actions; the environment executes them.

## Loop

1. Strategy selects an action from the masked action space.
2. `MultiReconEnv` / episode engine validates and runs it.
3. `ScanBackend` returns fixture XML (offline) or live Nmap output.
4. Parser updates knowledge / reachability; reward is computed.
5. `EpisodeLogger` appends to `events.jsonl` (source of truth for metrics).

```text
scenario YAML + experiment YAML
        → mrf-run
        → Strategy ↔ MultiReconEnv
        → ScanBackend → parser → knowledge → observation
        → EpisodeLogger → metrics / analysis → results/
```

## Fairness

NoRecon, Heuristic, Human oracle, Q-Learning, and DQN share the same action space, observation construction, rewards, budgets, and logging. Only the decision rule differs. Q-Learning / DQN train via `mrf-train`; evaluation loads a checkpoint from experiment YAML.

## Scan backends

- `offline_fixture` — committed XML under `scenarios/{id}/fixtures/` (default for confirmatory runs)
- `live` — real Nmap against a deployed range (`mrf-reset`)
- `replay` — re-execution from a prior episode's scan artefacts

## Logging

Per-episode artefacts live under `logs/`. **`events.jsonl` is authoritative**; `metrics.json` and experiment summaries are derived. See [mrf/logging/README.md](../mrf/logging/README.md).

## Cyber range

Scenarios deploy as Docker networks and containers (`mrf-reset`). Ground truth in YAML is used for metrics and validation, not exposed to strategies as privileged knowledge.

## Where to look in code

| Concern | Location |
| ------- | -------- |
| Episode step | `envs/episode.py`, `envs/multirecon_env.py` |
| Scan I/O | `mrf/executor/scan_backend.py` |
| Strategy registry | `mrf/strategy/` + `strategy/` |
| Campaigns | `mrf/experiment/runner.py` |
| RL train | `mrf/rl/` (`mrf-train`) |
