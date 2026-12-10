# Failure analysis — exp04_deep_encoder_iv_obs_v2

Automated classification of 1113 failure signals.

## action_loop

- **heuristic** / `ep_20261209T150706_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150706_heuristic_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150707_heuristic_s17` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150707_heuristic_s9` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150708_heuristic_s18` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- … and 115 more

## budget_exhaustion

- **heuristic** / `ep_20261209T150706_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150706_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150706_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150706_heuristic_s4` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150706_heuristic_s5` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 289 more

## observation_aliasing

- **q_learning** / `ep_20261209T150717_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150717_q_learning_s2` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150717_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150717_q_learning_s4` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150717_q_learning_s5` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- … and 191 more

## oracle_gap

- **heuristic** / `ep_20261209T150706_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=10
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150706_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150706_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150706_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150706_heuristic_s5` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- … and 220 more

## over_reconnaissance

- **heuristic** / `ep_20261209T150706_heuristic_s1` [note]
  - Root cause: continued 8 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150706_heuristic_s2` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150706_heuristic_s3` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150706_heuristic_s4` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150706_heuristic_s5` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 82 more

## scan_redundancy

- **heuristic** / `ep_20261209T150706_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150706_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150706_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150706_heuristic_s4` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150706_heuristic_s5` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- … and 186 more
