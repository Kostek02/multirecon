# Stopping report — exp05_constructs_budget_pressure

| Stop reason | Count |
| ----------- | ----: |
| dqn: budget exhausted (no stop action) | 10 |
| dqn: stop | 90 |
| heuristic: budget exhausted (no stop action) | 100 |
| human: stop | 1 |
| no_recon: immediate stop | 100 |
| q_learning: budget exhausted (no stop action) | 53 |
| q_learning: greedy stop | 47 |

## Termination reasons (all episodes)

| Strategy / reason | Count |
| ----------------- | ----: |
| dqn: budget_exhausted | 10 |
| dqn: stop | 90 |
| heuristic: budget_exhausted | 100 |
| human: stop | 1 |
| no_recon: stop | 100 |
| q_learning: budget_exhausted | 53 |
| q_learning: stop | 47 |

## Heuristic rule activation (all steps)

| Rule | Activations |
| ---- | ----------: |
| R2 | 83 |
| R3 | 100 |
| R4 | 218 |
| R6 | 475 |
| R7 | 141 |
