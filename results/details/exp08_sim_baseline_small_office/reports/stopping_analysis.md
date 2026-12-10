# Stopping report — exp08_sim_baseline_small_office

| Stop reason | Count |
| ----------- | ----: |
| dqn: stop | 100 |
| heuristic: R1 | 96 |
| heuristic: budget exhausted (no stop action) | 4 |
| q_learning: budget exhausted (no stop action) | 42 |
| q_learning: greedy stop | 58 |

## Termination reasons (all episodes)

| Strategy / reason | Count |
| ----------------- | ----: |
| dqn: stop | 100 |
| heuristic: budget_exhausted | 4 |
| heuristic: stop | 96 |
| q_learning: budget_exhausted | 42 |
| q_learning: stop | 58 |

## Heuristic rule activation (all steps)

| Rule | Activations |
| ---- | ----------: |
| R1 | 96 |
| R2 | 198 |
| R3 | 399 |
| R4 | 322 |
| R6 | 24 |
| R7 | 60 |
