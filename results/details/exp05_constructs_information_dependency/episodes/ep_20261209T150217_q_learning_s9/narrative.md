# Episode narrative: ep_20261209T150217_q_learning_s9

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 9
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=51.9443 | — |
| 2 | host_discovery(corp) | 4 | 0.00 | Q margin=31.692 | — |
| 3 | host_discovery(corp) | 0 | 0.00 | Q margin=12.1768 | redundant |
| 4 | service_scan(corp) | 3 | 0.00 | Q margin=16.9149 | — |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.2566 | — |
| 6 | service_scan(corp) | 2 | 0.00 | Q margin=3.2529 | — |
| 7 | host_discovery(corp) | 0 | 0.00 | Q margin=0.8037 | redundant |
| 8 | service_scan(ops) | 8 | 0.00 | Q margin=7.897 | — |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant |
| 11 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150217_q_learning_s9  strategy=q_learning  seed=9  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  host_discovery(corp)         +4h   0.44   0.19   0.00     39.0      26
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=40.9179 margin=31.692
      scan_duration_ms=0
   3  host_discovery(corp)           —   0.44   0.19   0.00     -3.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=12.9768 margin=12.1768
      scan_duration_ms=0
   4  service_scan(corp)           +3s   0.44   0.38   0.00     12.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=21.4238 margin=16.9149
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.2566 margin=3.2566
      scan_duration_ms=0
   6  service_scan(corp)        +1s,+1net   0.50   0.44   0.00     17.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=3.2529 margin=3.2529
      scan_duration_ms=0
   7  host_discovery(corp)           —   0.50   0.44   0.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.8037 margin=0.8037
      scan_duration_ms=0
   8  service_scan(ops)         +4h,+4s   0.75   0.69   0.00     57.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=7.897 margin=7.897
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.69   0.00     -3.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.75   0.69   0.00     -3.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.75   0.69   0.00     -3.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.75   0.69   0.00     -3.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       1
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.75   0.69   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 22 steps, critical=0.00, service=0.69, reason=budget_exhausted
```
