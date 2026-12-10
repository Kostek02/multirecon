# Episode narrative: ep_20261209T150228_q_learning_s66

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 66
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=51.9443 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=61.0929 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=40.9233 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=18.081 | — |
| 5 | host_discovery(corp) | 1 | 0.00 | Q margin=3.8661 | — |
| 6 | host_discovery(secure) | 3 | 1.00 | Q margin=5.61 | — |
| 7 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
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
| 23 | host_discovery(corp) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150228_q_learning_s66  strategy=q_learning  seed=66  backend=stochastic_fixture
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
      q_learning: Q=42.2782 margin=40.9233
      scan_duration_ms=0
   4  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=18.081 margin=18.081
   5  host_discovery(corp)         +1h   0.75   0.69   0.00      9.0      18
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.8661 margin=3.8661
      scan_duration_ms=0
   6  host_discovery(secure)       +3h   0.94   0.69   1.00     29.0      17 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=3
      q_learning: Q=5.61 margin=5.61
      scan_duration_ms=0
   7  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      16
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.94   0.69   1.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(corp)           —   0.94   0.69   1.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 23 steps, critical=1.00, service=0.69, reason=budget_exhausted
Critical discovered at step 6
```
