# Failure analysis — exp07_enterprise_scale

Automated classification of 1312 failure signals.

## action_loop

- **heuristic** / `ep_20261209T151335_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None`
- **heuristic** / `ep_20261209T151336_heuristic_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None`
- **heuristic** / `ep_20261209T151336_heuristic_s3` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None`
- **heuristic** / `ep_20261209T151336_heuristic_s5` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None`
- **heuristic** / `ep_20261209T151336_heuristic_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None -> host_discovery:db:None`
- … and 163 more

## budget_exhaustion

- **heuristic** / `ep_20261209T151335_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151336_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151336_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151336_heuristic_s5` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T151336_heuristic_s6` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 259 more

## observation_aliasing

- **q_learning** / `ep_20261209T151351_q_learning_s1` [note]
  - Root cause: unseen_state_rate=0.9767
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151351_q_learning_s2` [note]
  - Root cause: unseen_state_rate=0.9767
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151352_q_learning_s3` [note]
  - Root cause: unseen_state_rate=0.9767
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151352_q_learning_s4` [note]
  - Root cause: unseen_state_rate=0.9767
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T151352_q_learning_s5` [note]
  - Root cause: unseen_state_rate=0.9767
  - Explanation: identical observation, divergent optimal action
- … and 195 more

## oracle_gap

- **heuristic** / `ep_20261209T151335_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=18
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151336_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=18
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151336_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=18
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151336_heuristic_s4` [note]
  - Root cause: regret_vs_oracle_steps=5
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T151336_heuristic_s5` [note]
  - Root cause: regret_vs_oracle_steps=16
  - Explanation: Policy substantially longer than derived oracle path.
- … and 295 more

## premature_stop

- **no_recon** / `ep_20261209T151324_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T151324_no_recon_s2` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T151325_no_recon_s10` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T151325_no_recon_s11` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T151325_no_recon_s3` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 132 more

## scan_redundancy

- **heuristic** / `ep_20261209T151335_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.44
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151336_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.48
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151336_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.4
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151336_heuristic_s5` [note]
  - Root cause: redundant_scan_rate=0.6087
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T151336_heuristic_s6` [note]
  - Root cause: redundant_scan_rate=0.52
  - Explanation: redundancy_rate > 0.3
- … and 238 more
