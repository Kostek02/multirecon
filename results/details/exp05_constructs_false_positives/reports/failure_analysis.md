# Failure analysis — exp05_constructs_false_positives

Automated classification of 1485 failure signals.

## action_loop

- **heuristic** / `ep_20261209T145448_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None`
- **heuristic** / `ep_20261209T145448_heuristic_s3` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None`
- **heuristic** / `ep_20261209T145448_heuristic_s4` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None`
- **heuristic** / `ep_20261209T145448_heuristic_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None`
- **heuristic** / `ep_20261209T145449_heuristic_s12` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None -> host_discovery:honeypot:None`
- … and 134 more

## budget_exhaustion

- **heuristic** / `ep_20261209T145448_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145448_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145448_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145448_heuristic_s4` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145448_heuristic_s6` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 272 more

## observation_aliasing

- **q_learning** / `ep_20261209T145456_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.6364
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145457_q_learning_s10` [note]
  - Root cause: unseen_state_rate=0.6364
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145457_q_learning_s12` [note]
  - Root cause: unseen_state_rate=0.6364
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145457_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.5455
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145457_q_learning_s4` [note]
  - Root cause: unseen_state_rate=0.6364
  - Explanation: identical observation, divergent optimal action
- … and 172 more

## oracle_gap

- **heuristic** / `ep_20261209T145448_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145448_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145448_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145448_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145448_heuristic_s6` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- … and 293 more

## over_reconnaissance

- **heuristic** / `ep_20261209T145448_heuristic_s1` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145448_heuristic_s2` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145448_heuristic_s3` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145448_heuristic_s4` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145448_heuristic_s6` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 242 more

## premature_stop

- **no_recon** / `ep_20261209T145441_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145441_no_recon_s10` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145441_no_recon_s11` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145441_no_recon_s12` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145441_no_recon_s13` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 95 more

## scan_redundancy

- **heuristic** / `ep_20261209T145448_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145448_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145448_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145448_heuristic_s4` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145448_heuristic_s6` [note]
  - Root cause: redundant_scan_rate=0.6
  - Explanation: redundancy_rate > 0.3
- … and 242 more
