# Failure analysis — exp01_reconnaissance_foundations

Automated classification of 316 failure signals.

## action_loop

- **q_learning** / `ep_20261209T144409_q_learning_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T144410_q_learning_s11` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T144410_q_learning_s12` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T144410_q_learning_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- **q_learning** / `ep_20261209T144410_q_learning_s8` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None -> host_discovery:dmz:None`
- … and 28 more

## budget_exhaustion

- **q_learning** / `ep_20261209T144409_q_learning_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T144410_q_learning_s11` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T144410_q_learning_s12` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T144410_q_learning_s6` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **q_learning** / `ep_20261209T144410_q_learning_s8` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 28 more

## observation_aliasing

- **q_learning** / `ep_20261209T144409_q_learning_s2` [note]
  - Root cause: unseen_state_rate=0.9792
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T144410_q_learning_s11` [note]
  - Root cause: unseen_state_rate=0.9792
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T144410_q_learning_s12` [note]
  - Root cause: unseen_state_rate=0.9792
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T144410_q_learning_s6` [note]
  - Root cause: unseen_state_rate=0.9792
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T144410_q_learning_s8` [note]
  - Root cause: unseen_state_rate=0.9792
  - Explanation: identical observation, divergent optimal action
- … and 37 more

## oracle_gap

- **heuristic** / `ep_20261209T144407_heuristic_s74` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T144409_q_learning_s2` [note]
  - Root cause: regret_vs_oracle_steps=44
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T144410_q_learning_s11` [note]
  - Root cause: regret_vs_oracle_steps=44
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T144410_q_learning_s12` [note]
  - Root cause: regret_vs_oracle_steps=44
  - Explanation: Policy substantially longer than derived oracle path.
- **q_learning** / `ep_20261209T144410_q_learning_s5` [note]
  - Root cause: regret_vs_oracle_steps=4
  - Explanation: Policy substantially longer than derived oracle path.
- … and 39 more

## over_reconnaissance

- **q_learning** / `ep_20261209T144411_q_learning_s20` [note]
  - Root cause: continued 23 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T144412_q_learning_s26` [note]
  - Root cause: continued 44 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **q_learning** / `ep_20261209T144418_q_learning_s97` [note]
  - Root cause: continued 44 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion

## premature_stop

- **no_recon** / `ep_20261209T144354_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T144354_no_recon_s2` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T144354_no_recon_s3` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T144355_no_recon_s10` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T144355_no_recon_s11` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 95 more

## scan_redundancy

- **heuristic** / `ep_20261209T144403_heuristic_s22` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T144404_heuristic_s27` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T144405_heuristic_s47` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T144406_heuristic_s54` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T144408_heuristic_s86` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- … and 56 more
