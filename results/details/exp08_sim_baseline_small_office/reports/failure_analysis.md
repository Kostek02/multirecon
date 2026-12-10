# Failure analysis — exp08_sim_baseline_small_office

Automated classification of 457 failure signals.

## action_loop

- **heuristic** / `ep_20261209T151105_heuristic_s15` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None`
- **heuristic** / `ep_20261209T151106_heuristic_s18` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **heuristic** / `ep_20261209T151107_heuristic_s31` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **heuristic** / `ep_20261209T151113_heuristic_s99` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None -> host_discovery:server_lan:None`
- **q_learning** / `ep_20261209T151113_q_learning_s3` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- … and 37 more

## budget_exhaustion

- **heuristic** / `ep_20261209T151105_heuristic_s15` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151106_heuristic_s18` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151107_heuristic_s31` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151113_heuristic_s99` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T151113_q_learning_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 41 more

## observation_aliasing

- **q_learning** / `ep_20261209T151113_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.7333
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151115_q_learning_s14` [note]
  - Root cause: unseen_state_rate=0.7667
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151115_q_learning_s15` [note]
  - Root cause: unseen_state_rate=0.7333
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151115_q_learning_s17` [note]
  - Root cause: unseen_state_rate=0.7
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151115_q_learning_s20` [note]
  - Root cause: unseen_state_rate=0.7667
  - Explanation: identical observation, divergent optimal action
- … and 124 more

## oracle_gap

- **heuristic** / `ep_20261209T151104_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151104_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151104_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=5
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151104_heuristic_s5` [note]
  - Root cause: regret_vs_oracle_steps=5
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151105_heuristic_s10` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- … and 128 more

## over_reconnaissance

- **heuristic** / `ep_20261209T151104_heuristic_s3` [note]
  - Root cause: continued 3 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T151104_heuristic_s4` [note]
  - Root cause: continued 4 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T151105_heuristic_s15` [note]
  - Root cause: continued 12 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T151106_heuristic_s20` [note]
  - Root cause: continued 3 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T151106_heuristic_s21` [note]
  - Root cause: continued 3 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 42 more

## scan_redundancy

- **heuristic** / `ep_20261209T151105_heuristic_s15` [note]
  - Root cause: redundant_scan_rate=0.6364
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151106_heuristic_s18` [note]
  - Root cause: redundant_scan_rate=0.8824
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151106_heuristic_s24` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151107_heuristic_s31` [note]
  - Root cause: redundant_scan_rate=0.8824
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151108_heuristic_s45` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- … and 55 more
