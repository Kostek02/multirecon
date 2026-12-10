# Failure analysis — exp08_sim_baseline_tiny_office

Automated classification of 197 failure signals.

## action_loop

- **q_learning** / `ep_20261209T150923_q_learning_s23` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T150923_q_learning_s27` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T150926_q_learning_s59` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T150927_q_learning_s68` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T150929_q_learning_s89` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`

## budget_exhaustion

- **q_learning** / `ep_20261209T150923_q_learning_s23` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T150923_q_learning_s27` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T150926_q_learning_s59` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T150927_q_learning_s68` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T150929_q_learning_s89` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.

## observation_aliasing

- **q_learning** / `ep_20261209T150923_q_learning_s23` [note]
  - Root cause: unseen_state_rate=0.8085
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150926_q_learning_s59` [note]
  - Root cause: unseen_state_rate=0.8085
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150927_q_learning_s68` [note]
  - Root cause: unseen_state_rate=0.9111
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150929_q_learning_s89` [note]
  - Root cause: unseen_state_rate=0.8936
  - Explanation: identical observation, divergent optimal action
- **dqn** / `ep_20261209T150931_dqn_s1` [note]
  - Root cause: unseen_state_rate=1.0
  - Explanation: identical observation, divergent optimal action
- … and 99 more

## oracle_gap

- **heuristic** / `ep_20261209T150918_heuristic_s74` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T150921_q_learning_s8` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T150922_q_learning_s17` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T150922_q_learning_s20` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T150923_q_learning_s23` [note]
  - Root cause: regret_vs_oracle_steps=43
  - Explanation: Policy substantially longer than derived oracle path.
- … and 11 more

## over_reconnaissance

- **q_learning** / `ep_20261209T150922_q_learning_s17` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T150922_q_learning_s20` [note]
  - Root cause: continued 8 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T150923_q_learning_s23` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T150923_q_learning_s27` [note]
  - Root cause: continued 40 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T150926_q_learning_s59` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 28 more

## scan_redundancy

- **heuristic** / `ep_20261209T150913_heuristic_s22` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150914_heuristic_s27` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150916_heuristic_s47` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150916_heuristic_s54` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150919_heuristic_s86` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- … and 29 more
