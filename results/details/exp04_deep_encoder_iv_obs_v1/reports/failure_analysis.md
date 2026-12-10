# Failure analysis — exp04_deep_encoder_iv_obs_v1

Automated classification of 867 failure signals.

## action_loop

- **heuristic** / `ep_20261209T150454_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150507_heuristic_s6` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150507_heuristic_s9` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150508_heuristic_s17` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- **heuristic** / `ep_20261209T150508_heuristic_s18` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None -> host_discovery:dc:None`
- … and 24 more

## budget_exhaustion

- **heuristic** / `ep_20261209T150454_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150506_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150507_heuristic_s10` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150507_heuristic_s11` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T150507_heuristic_s3` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 258 more

## observation_aliasing

- **q_learning** / `ep_20261209T150518_q_learning_s10` [note]
  - Root cause: unseen_state_rate=0.5294
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150521_q_learning_s36` [note]
  - Root cause: unseen_state_rate=0.9583
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150527_q_learning_s88` [note]
  - Root cause: unseen_state_rate=0.7059
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T150528_q_learning_s100` [note]
  - Root cause: unseen_state_rate=0.5294
  - Explanation: identical observation, divergent optimal action
- **dqn** / `ep_20261209T150529_dqn_s1` [note]
  - Root cause: unseen_state_rate=0.8182
  - Explanation: identical observation, divergent optimal action
- … and 99 more

## oracle_gap

- **heuristic** / `ep_20261209T150454_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=10
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150506_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150507_heuristic_s10` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150507_heuristic_s11` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T150507_heuristic_s3` [note]
  - Root cause: regret_vs_oracle_steps=8
  - Explanation: Policy substantially longer than derived oracle path.
- … and 174 more

## over_reconnaissance

- **heuristic** / `ep_20261209T150454_heuristic_s1` [note]
  - Root cause: continued 8 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150506_heuristic_s2` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150507_heuristic_s10` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150507_heuristic_s11` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T150507_heuristic_s3` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 90 more

## premature_stop

- **q_learning** / `ep_20261209T150518_q_learning_s5` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **q_learning** / `ep_20261209T150518_q_learning_s8` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **q_learning** / `ep_20261209T150518_q_learning_s9` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **q_learning** / `ep_20261209T150519_q_learning_s15` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **q_learning** / `ep_20261209T150519_q_learning_s17` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 11 more

## scan_redundancy

- **heuristic** / `ep_20261209T150454_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.5
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150506_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150507_heuristic_s10` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150507_heuristic_s11` [note]
  - Root cause: redundant_scan_rate=0.4167
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T150507_heuristic_s3` [note]
  - Root cause: redundant_scan_rate=0.3333
  - Explanation: redundancy_rate > 0.3
- … and 176 more
