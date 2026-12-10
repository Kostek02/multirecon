# Failure analysis — exp05_constructs_sparse_observation

Automated classification of 1334 failure signals.

## action_loop

- **heuristic** / `ep_20261209T145718_heuristic_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145718_heuristic_s4` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145718_heuristic_s5` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145718_heuristic_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145719_heuristic_s10` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- … and 138 more

## budget_exhaustion

- **heuristic** / `ep_20261209T145718_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145718_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145718_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145718_heuristic_s4` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145718_heuristic_s5` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 240 more

## observation_aliasing

- **q_learning** / `ep_20261209T145726_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.7692
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145727_q_learning_s11` [note]
  - Root cause: unseen_state_rate=0.6364
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145727_q_learning_s12` [note]
  - Root cause: unseen_state_rate=0.8571
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145727_q_learning_s13` [note]
  - Root cause: unseen_state_rate=0.5455
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145727_q_learning_s5` [note]
  - Root cause: unseen_state_rate=0.5455
  - Explanation: identical observation, divergent optimal action
- … and 115 more

## oracle_gap

- **heuristic** / `ep_20261209T145718_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=7
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145718_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=7
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145718_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=7
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145718_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=7
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145718_heuristic_s5` [note]
  - Root cause: regret_vs_oracle_steps=9
  - Explanation: Policy substantially longer than derived oracle path.
- … and 233 more

## over_reconnaissance

- **heuristic** / `ep_20261209T145718_heuristic_s1` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145718_heuristic_s2` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145718_heuristic_s3` [note]
  - Root cause: continued 3 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145718_heuristic_s4` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145718_heuristic_s5` [note]
  - Root cause: continued 8 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 197 more

## premature_stop

- **no_recon** / `ep_20261209T145710_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145710_no_recon_s10` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145710_no_recon_s2` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145710_no_recon_s3` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145710_no_recon_s4` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 110 more

## scan_redundancy

- **heuristic** / `ep_20261209T145718_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145718_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145718_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.7
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145718_heuristic_s4` [note]
  - Root cause: redundant_scan_rate=0.7
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145718_heuristic_s5` [note]
  - Root cause: redundant_scan_rate=0.75
  - Explanation: redundancy_rate > 0.3
- … and 266 more
