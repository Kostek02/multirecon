# Stopping report — exp05_constructs_false_positives

| Stop reason | Count |
| ----------- | ----: |
| dqn: budget exhausted (no stop action) | 79 |
| dqn: stop | 21 |
| heuristic: R1 | 2 |
| heuristic: budget exhausted (no stop action) | 98 |
| human: stop | 1 |
| no_recon: immediate stop | 100 |
| q_learning: budget exhausted (no stop action) | 100 |

## Termination reasons (all episodes)

| Strategy / reason | Count |
| ----------------- | ----: |
| dqn: budget_exhausted | 79 |
| dqn: stop | 21 |
| heuristic: budget_exhausted | 98 |
| heuristic: stop | 2 |
| human: stop | 1 |
| no_recon: stop | 100 |
| q_learning: budget_exhausted | 100 |

## Heuristic rule activation (all steps)

| Rule | Activations |
| ---- | ----------: |
| R1 | 2 |
| R2 | 197 |
| R3 | 106 |
| R4 | 337 |
| R6 | 537 |
| R7 | 2 |
