# Episode narrative: ep_20261209T150222_q_learning_s34

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 5 | 0.00 | Q margin=51.9443 | — |
| 2 | host_discovery(corp) | 4 | 0.00 | Q margin=20.0026 | — |
| 3 | service_scan(corp) | 5 | 0.00 | Q margin=8.6809 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.61 | — |
| 5 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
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
| 23 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 24 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 25 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 26 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150222_q_learning_s34  strategy=q_learning  seed=34  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s,+1net   0.12   0.12   0.00     42.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  host_discovery(corp)         +4h   0.38   0.12   0.00     39.0      26
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=20.0026 margin=20.0026
      scan_duration_ms=0
   3  service_scan(corp)        +4s,+1net   0.38   0.38   0.00     32.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=8.6809 margin=8.6809
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.44   0.38   0.00      9.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.61 margin=2.61
      scan_duration_ms=0
   5  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.44   0.38   0.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  24  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  25  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  26  host_discovery(corp)           —   0.44   0.38   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 26 steps, critical=0.00, service=0.38, reason=budget_exhausted
```
