# Reconnaissance strategies

The independent variable in MultiRecon. Implementations live in `strategy/`; the runner registry is under `mrf/strategy/`.

All groups share the same observations, action masks, rewards, and logs. Only the policy differs.

## NoRecon

Lower-bound baseline. Selects `stop` on the first decision step — no scans, minimal cost, expected low coverage. Useful as a control for whether recon does anything at all.

## Heuristic

Rule-based automated recon (methodology-inspired). Rules see knowledge state and `valid_actions()` only — not `critical_assets`, host roles, or ground-truth service maps. Deterministic; may emit a `heuristic_rule` label per step for debugging. Tends to keep scanning when a catalogue looks incomplete, which can look inefficient on stopping / VoI labs.

## Human (expert oracle)

Upper-bound reference — **not** a human-subjects study. Interactive CLI exists for demos (`mrf-run episode --strategy human`), but batch campaigns use a **scripted expert path** (validator-optimal sequence per scenario). Reports may say "oracle"; campaign YAML still uses `strategy: human`.

## Q-Learning

Tabular learner over the observation vector (`envs/observation.py`). Train with `mrf-train`; evaluate with a frozen checkpoint (`epsilon=0`). Observation aliasing is coarse (flags + counts), so transfer across topologies is limited on purpose. Checkpoints used in confirmatory evals are under `tests/fixtures/checkpoints/`.

Typical hyperparameters (see training YAML): alpha 0.1, gamma 0.95, epsilon annealed over training episodes.

## DQN

Deep Q-Network variant of the same MDP. Same train / eval split as tabular Q-Learning (`learner: dqn` in training YAML). Used where the tabular state space is a poor fit; still evaluated through the same episode runner and metrics pipeline. Needs PyTorch (`pip install -e ".[torch]"`).

## VoI-greedy (adjunct)

Registered as `voi_greedy`. Simple value-of-information heuristic used in some instrument / VoI checks. **Not** one of the five main dissertation comparison groups.

## Stopping (fairness note)

| Strategy | Typical stop behaviour |
| -------- | ---------------------- |
| NoRecon | Immediate `stop` |
| Heuristic | Catalogue / rule completeness proxy |
| Human oracle | End of scripted optimal path |
| Q-Learning / DQN | Greedy policy from trained values |

Compare groups on shared dependent variables (coverage, cost, steps after critical discovery, etc.), not on whether a heuristic was retuned to match construct-lab optima.
