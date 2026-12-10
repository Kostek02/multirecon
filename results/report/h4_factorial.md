# H4 factorial — observation encoding × algorithm

Scenario: `deep_chain_v1`. n=100 episodes per cell.  
**Compact encoder** = machine id `obs_v1` (catalogue flags + counts).  
**Structured encoder** = machine id `obs_v2` (per-host / reachability / budget features).  
See [`NAMING.md`](NAMING.md). Per-campaign auto-verdict is exploratory; this table is the confirmatory synthesis.

## Critical coverage (mean)

| Strategy | Compact (`obs_v1`) | Structured (`obs_v2`) | Δ (structured − compact) |
| --- | ---: | ---: | ---: |
| dqn | 0.00 | 0.71 | +0.71 |
| q_learning | 0.53 | 0.00 | −0.53 |
| heuristic | 0.94 | 0.94 | 0.00 |

Encoding flips learner success; heuristic is stable. Algorithm alone does not dominate.

## Compact encoder descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 0.0000 [0.0000, 0.0000] | 0.6425 | 0.6400 | 2.8622 | 10.3 | 0.0 | 0.0000 |
| heuristic | 100 | 0.9400 [0.8900, 0.9800] | 0.9270 | 0.4715 | 1.9702 | 16.2 | 4.9 | 0.0000 |
| q_learning | 100 | 0.5300 [0.4300, 0.6200] | 0.9060 | 0.6600 | 2.9489 | 12.2 | 1.3 | 0.2600 |

## Structured encoder descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 0.7100 [0.6200, 0.7900] | 0.9380 | 0.8490 | 3.5342 | 11.2 | 0.5 | 0.3600 |
| heuristic | 100 | 0.9400 [0.8900, 0.9800] | 0.9270 | 0.4715 | 1.9702 | 16.2 | 4.9 | 0.0000 |
| q_learning | 100 | 0.0000 [0.0000, 0.0000] | 0.3000 | 0.2165 | 0.4582 | 23.5 | 0.0 | 0.0000 |
