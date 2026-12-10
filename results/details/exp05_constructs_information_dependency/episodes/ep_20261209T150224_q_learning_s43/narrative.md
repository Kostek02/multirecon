# Episode narrative: ep_20261209T150224_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 43
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=51.9443 | — |
| 2 | service_scan(corp) | 9 | 0.00 | Q margin=61.0929 | — |
| 3 | subnet_discovery(ops) | 3 | 0.00 | Q margin=25.34 | — |
| 4 | host_discovery(ops) | 1 | 0.00 | Q margin=7.6701 | — |
| 5 | service_scan(ops) | 4 | 0.00 | Q margin=20.4824 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=25.0633 | — |
| 7 | host_discovery(secure) | 3 | 1.00 | Q margin=18.4299 | — |
| 8 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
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

## ASCII summary

```
Episode: ep_20261209T150224_q_learning_s43  strategy=q_learning  seed=43  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  service_scan(corp)        +4h,+4s,+1net   0.50   0.50   0.00     72.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=9
      q_learning: Q=88.0904 margin=61.0929
      scan_duration_ms=0
   3  subnet_discovery(ops)        +3h   0.69   0.50   0.00     28.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=37.787 margin=25.34
      scan_duration_ms=0
   4  host_discovery(ops)          +1h   0.75   0.50   0.00      9.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=7.6701 margin=7.6701
      scan_duration_ms=0
   5  service_scan(ops)            +4s   0.75   0.75   0.00     17.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=20.4824 margin=20.4824
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=25.0633 margin=25.0633
   7  host_discovery(secure)       +3h   0.94   0.75   1.00     29.0      15 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=3
      q_learning: Q=18.4299 margin=18.4299
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.94   0.75   1.00     -3.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.94   0.75   1.00     -3.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.94   0.75   1.00     -3.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.94   0.75   1.00     -3.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.94   0.75   1.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.94   0.75   1.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 22 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 7
```
