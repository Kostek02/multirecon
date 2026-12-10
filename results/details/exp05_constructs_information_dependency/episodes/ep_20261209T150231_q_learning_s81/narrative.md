# Episode narrative: ep_20261209T150231_q_learning_s81

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 81
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=51.9443 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=61.0929 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=28.6541 | — |
| 4 | host_discovery(corp) | 1 | 0.00 | Q margin=2.092 | — |
| 5 | host_discovery(ops) | 0 | 0.00 | Q margin=0.0 | redundant |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.5617 | redundant |
| 7 | pivot(bastion01) | 1 | 0.00 | Q margin=11.3487 | — |
| 8 | host_discovery(secure) | 4 | 1.00 | Q margin=2.9 | — |
| 9 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 23 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150231_q_learning_s81  strategy=q_learning  seed=81  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      q_learning: Q=88.0904 margin=61.0929
      scan_duration_ms=0
   3  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=35.0641 margin=28.6541
      scan_duration_ms=0
   4  host_discovery(corp)         +1h   0.75   0.69   0.00      9.0      20
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.092 margin=2.092
      scan_duration_ms=0
   5  host_discovery(ops)            —   0.75   0.69   0.00     -3.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.75   0.69   0.00     -3.0      18
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.5617 margin=0.5617
      scan_duration_ms=0
   7  pivot(bastion01)           +1net   0.75   0.69   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=11.3487 margin=11.3487
   8  host_discovery(secure)       +4h   1.00   0.69   1.00     39.0      15 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      q_learning: Q=2.9 margin=2.9
      scan_duration_ms=0
   9  host_discovery(corp)           —   1.00   0.69   1.00     -3.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   1.00   0.69   1.00     -3.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   1.00   0.69   1.00     -3.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   1.00   0.69   1.00     -3.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   1.00   0.69   1.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(corp)           —   1.00   0.69   1.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 23 steps, critical=1.00, service=0.69, reason=budget_exhausted
Critical discovered at step 8
```
