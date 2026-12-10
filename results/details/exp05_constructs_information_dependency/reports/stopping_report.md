# Stopping report — exp05_constructs_information_dependency

| Stop reason | Count |
| ----------- | ----: |
| dqn: budget exhausted (no stop action) | 2 |
| dqn: stop | 98 |
| heuristic: R1 | 49 |
| heuristic: budget exhausted (no stop action) | 51 |
| human: stop | 1 |
| no_recon: immediate stop | 100 |
| q_learning: budget exhausted (no stop action) | 99 |
| q_learning: greedy stop | 1 |

## Termination reasons (all episodes)

| Strategy / reason | Count |
| ----------------- | ----: |
| dqn: budget_exhausted | 2 |
| dqn: stop | 98 |
| heuristic: budget_exhausted | 51 |
| heuristic: stop | 49 |
| human: stop | 1 |
| no_recon: stop | 100 |
| q_learning: budget_exhausted | 99 |
| q_learning: stop | 1 |

## Heuristic rule activation (all steps)

| Rule | Activations |
| ---- | ----------: |
| R1 | 49 |
| R2 | 94 |
| R3 | 500 |
| R4 | 401 |
| R6 | 424 |
| R7 | 16 |
