# Failure analysis — exp05_constructs_budget_pressure

Automated classification of 927 failure signals.

## action_loop

- **heuristic** / `ep_20261209T145228_heuristic_s1` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145228_heuristic_s2` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145229_heuristic_s10` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145229_heuristic_s11` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- **heuristic** / `ep_20261209T145229_heuristic_s12` [warning]
  - Root cause: repeated action cycle detected in trajectory
  - Explanation: Policy entered a scan/pivot loop without information gain.
  - Example trace: `host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None -> host_discovery:internal:None`
- … and 98 more

## budget_exhaustion

- **heuristic** / `ep_20261209T145228_heuristic_s1` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145228_heuristic_s2` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145229_heuristic_s10` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145229_heuristic_s11` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- **heuristic** / `ep_20261209T145229_heuristic_s12` [warning]
  - Root cause: action budget exhausted before objective complete
  - Explanation: Policy failed to reach critical assets within budget.
- … and 158 more

## observation_aliasing

- **q_learning** / `ep_20261209T145237_q_learning_s12` [note]
  - Root cause: unseen_state_rate=0.7
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145237_q_learning_s6` [note]
  - Root cause: unseen_state_rate=0.7
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145237_q_learning_s9` [note]
  - Root cause: unseen_state_rate=0.7
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145241_q_learning_s58` [note]
  - Root cause: unseen_state_rate=0.7
  - Explanation: identical observation, divergent optimal action
- **q_learning** / `ep_20261209T145241_q_learning_s59` [note]
  - Root cause: unseen_state_rate=0.8
  - Explanation: identical observation, divergent optimal action
- … and 105 more

## oracle_gap

- **heuristic** / `ep_20261209T145228_heuristic_s1` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145228_heuristic_s2` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145229_heuristic_s10` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145229_heuristic_s11` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- **heuristic** / `ep_20261209T145229_heuristic_s12` [note]
  - Root cause: regret_vs_oracle_steps=6
  - Explanation: Policy substantially longer than derived oracle path.
- … and 140 more

## over_reconnaissance

- **heuristic** / `ep_20261209T145228_heuristic_s1` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145228_heuristic_s2` [note]
  - Root cause: continued 5 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145229_heuristic_s10` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145229_heuristic_s11` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- **heuristic** / `ep_20261209T145229_heuristic_s12` [note]
  - Root cause: continued 6 steps after critical discovery
  - Explanation: steps_after_critical > 2 with budget exhaustion
- … and 124 more

## premature_stop

- **no_recon** / `ep_20261209T145221_no_recon_s1` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145221_no_recon_s10` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145221_no_recon_s11` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145221_no_recon_s12` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- **no_recon** / `ep_20261209T145221_no_recon_s13` [warning]
  - Root cause: stopped before full critical coverage
  - Explanation: stop before critical_coverage >= 1.0
  - Example trace: `stop:None:None`
- … and 96 more

## scan_redundancy

- **heuristic** / `ep_20261209T145228_heuristic_s1` [note]
  - Root cause: redundant_scan_rate=0.6667
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145228_heuristic_s2` [note]
  - Root cause: redundant_scan_rate=0.6667
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145229_heuristic_s10` [note]
  - Root cause: redundant_scan_rate=0.6667
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145229_heuristic_s11` [note]
  - Root cause: redundant_scan_rate=0.6667
  - Explanation: redundancy_rate > 0.3
- **heuristic** / `ep_20261209T145229_heuristic_s12` [note]
  - Root cause: redundant_scan_rate=0.6667
  - Explanation: redundancy_rate > 0.3
- … and 171 more
