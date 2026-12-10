# Failure analysis — exp05_constructs_information_dependency

Automated classification of 1053 failure signals.

## action_loop

- **heuristic** / `ep_20261209T150202_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None`
- **heuristic** / `ep_20261209T150203_heuristic_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None`
- **heuristic** / `ep_20261209T150203_heuristic_s3` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None`
- **heuristic** / `ep_20261209T150203_heuristic_s4` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None -> host_discovery:secure:None`
- **heuristic** / `ep_20261209T150203_heuristic_s5` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None -> host_discovery:ops:None`
- … and 123 more

## budget_exhaustion

- **heuristic** / `ep_20261209T150202_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150203_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150203_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150203_heuristic_s4` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150203_heuristic_s5` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 147 more

## observation_aliasing

- **q_learning** / `ep_20261209T150216_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.7273
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150216_q_learning_s2` [note]
  - Root cause: unseen_state_rate=0.75
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150216_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.5455
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150216_q_learning_s4` [note]
  - Root cause: unseen_state_rate=0.6818
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150216_q_learning_s5` [note]
  - Root cause: unseen_state_rate=0.625
  - Explanation: identical observation, divergent optimal action
- … and 155 more

## oracle_gap

- **heuristic** / `ep_20261209T150202_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=13
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150203_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=13
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150203_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=12
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150203_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=13
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150203_heuristic_s5` [note]
  - Root cause: regret_vs_oracle_steps=12
  - Explanation: Policy substantially longer than derived oracle path.
- … and 233 more

## over_reconnaissance

- **heuristic** / `ep_20261209T150202_heuristic_s1` [note]
  - Root cause: continued 9 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150203_heuristic_s2` [note]
  - Root cause: continued 9 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150203_heuristic_s4` [note]
  - Root cause: continued 9 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150203_heuristic_s6` [note]
  - Root cause: continued 9 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150203_heuristic_s8` [note]
  - Root cause: continued 9 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 109 more

## premature_stop

- **no_recon** / `ep_20261209T150154_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T150154_no_recon_s2` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T150154_no_recon_s3` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T150154_no_recon_s4` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T150154_no_recon_s5` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 97 more

## scan_redundancy

- **heuristic** / `ep_20261209T150202_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150203_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150203_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.5556
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150203_heuristic_s4` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150203_heuristic_s5` [note]
  - Root cause: redundant_scan_rate=0.6111
  - Explanation: redundancy_rate > 0.3
- … and 154 more
