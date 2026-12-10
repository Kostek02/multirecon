# Episode narrative: ep_20261209T150223_q_learning_s40

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 40
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=51.9443 | — |
| 2 | subnet_discovery(dmz) | 2 | 0.00 | Q margin=19.5785 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=35.2497 | — |
| 4 | host_discovery(corp) | 3 | 0.00 | Q margin=2.9 | — |
| 5 | host_discovery(corp) | 0 | 0.00 | Q margin=0.9 | redundant |
| 6 | host_discovery(corp) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 7 | service_scan(corp) | 3 | 0.00 | Q margin=0.0 | — |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant |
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
| 23 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150223_q_learning_s40  strategy=q_learning  seed=40  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.12   0.12   0.00     27.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  subnet_discovery(dmz)        +2h   0.25   0.12   0.00     18.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=20.4785 margin=19.5785
      scan_duration_ms=0
   3  service_scan(dmz)         +1s,+1net   0.25   0.19   0.00     17.0      22
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=35.2497 margin=35.2497
      scan_duration_ms=0
   4  host_discovery(corp)         +3h   0.44   0.19   0.00     29.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=2.9 margin=2.9
      scan_duration_ms=0
   5  host_discovery(corp)           —   0.44   0.19   0.00     -3.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   6  host_discovery(corp)         +1h   0.50   0.19   0.00      9.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  service_scan(corp)           +3s   0.50   0.38   0.00     12.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.50   0.38   0.00     -3.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.50   0.38   0.00     -3.0      14
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.50   0.38   0.00     -3.0      13
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.50   0.38   0.00     -3.0      12
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.50   0.38   0.00     -3.0      11
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.50   0.38   0.00     -3.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(corp)           —   0.50   0.38   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 23 steps, critical=0.00, service=0.38, reason=budget_exhausted
```
