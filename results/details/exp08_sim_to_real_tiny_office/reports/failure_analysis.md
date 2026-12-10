# Failure analysis — exp08_sim_to_real_tiny_office

Automated classification of 300 failure signals.

## action_loop

- **q_learning** / `ep_20261209T154708_q_learning_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T155132_q_learning_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T155555_q_learning_s3` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T160018_q_learning_s4` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T160414_q_learning_s5` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- … and 25 more

## budget_exhaustion

- **q_learning** / `ep_20261209T154708_q_learning_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T155132_q_learning_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T155555_q_learning_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T160018_q_learning_s4` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T160414_q_learning_s5` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 25 more

## observation_aliasing

- **q_learning** / `ep_20261209T154708_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.9348
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T155132_q_learning_s2` [note]
  - Root cause: unseen_state_rate=0.9348
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T155555_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.9348
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T160018_q_learning_s4` [note]
  - Root cause: unseen_state_rate=0.9348
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T160414_q_learning_s5` [note]
  - Root cause: unseen_state_rate=0.9348
  - Explanation: identical observation, divergent optimal action
- … and 55 more

## oracle_gap

- **q_learning** / `ep_20261209T154708_q_learning_s1` [note]
  - Root cause: regret_vs_oracle_steps=42
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T155132_q_learning_s2` [note]
  - Root cause: regret_vs_oracle_steps=42
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T155555_q_learning_s3` [note]
  - Root cause: regret_vs_oracle_steps=42
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T160018_q_learning_s4` [note]
  - Root cause: regret_vs_oracle_steps=42
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T160414_q_learning_s5` [note]
  - Root cause: regret_vs_oracle_steps=42
  - Explanation: Policy substantially longer than derived oracle path.
- … and 55 more

## over_reconnaissance

- **q_learning** / `ep_20261209T154708_q_learning_s1` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T155132_q_learning_s2` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T155555_q_learning_s3` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T160018_q_learning_s4` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T160414_q_learning_s5` [note]
  - Root cause: continued 43 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 55 more

## scan_redundancy

- **q_learning** / `ep_20261209T154708_q_learning_s1` [note]
  - Root cause: redundant_scan_rate=0.9556
  - Explanation: redundancy_rate > 0.3
- **q_learning** / `ep_20261209T155132_q_learning_s2` [note]
  - Root cause: redundant_scan_rate=0.9556
  - Explanation: redundancy_rate > 0.3
- **q_learning** / `ep_20261209T155555_q_learning_s3` [note]
  - Root cause: redundant_scan_rate=0.9556
  - Explanation: redundancy_rate > 0.3
- **q_learning** / `ep_20261209T160018_q_learning_s4` [note]
  - Root cause: redundant_scan_rate=0.9556
  - Explanation: redundancy_rate > 0.3
- **q_learning** / `ep_20261209T160414_q_learning_s5` [note]
  - Root cause: redundant_scan_rate=0.9556
  - Explanation: redundancy_rate > 0.3
- … and 55 more
