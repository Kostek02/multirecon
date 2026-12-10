# Behaviour comparison — `exp05_constructs_sparse_observation`

## Mean trajectory distance (within strategy)

| Strategy | Mean distance | Fingerprints |
| --- | ---: | ---: |
| dqn | 0.3778 | 100 |
| heuristic | 0.4696 | 100 |
| human | 0.0000 | 1 |
| no_recon | 0.0000 | 100 |
| q_learning | 0.5888 | 100 |

## Failure mode taxonomy

- **over_reconnaissance:** steps_after_critical > 2 with budget exhaustion
- **wrong_pivot:** pivot into trap subnet before critical discovery
- **premature_stop:** stop before critical_coverage >= 1.0
- **scan_redundancy:** redundancy_rate > 0.3
- **deception_susceptible:** false positive host acted upon
- **observation_aliasing:** identical observation, divergent optimal action

