# Episode narrative: ep_20261209T150231_q_learning_s84

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 84
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=51.9443 | — |
| 2 | subnet_discovery(dmz) | 2 | 0.00 | Q margin=19.5785 | — |
| 3 | service_scan(dmz) | 3 | 0.00 | Q margin=35.2497 | — |
| 4 | service_scan(corp) | 6 | 0.00 | Q margin=37.8018 | — |
| 5 | host_discovery(corp) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 6 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 8 | service_scan(corp) | 2 | 0.00 | Q margin=0.0 | — |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=1.4936 | redundant |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=18.0079 | — |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150231_q_learning_s84  strategy=q_learning  seed=84  backend=stochastic_fixture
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
   3  service_scan(dmz)         +2s,+1net   0.25   0.25   0.00     22.0      22
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=35.2497 margin=35.2497
      scan_duration_ms=0
   4  service_scan(corp)        +3h,+3s   0.44   0.44   0.00     42.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=51.5538 margin=37.8018
      scan_duration_ms=0
   5  host_discovery(corp)         +1h   0.50   0.44   0.00      9.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(corp)           —   0.50   0.44   0.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.50   0.44   0.00     -3.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  service_scan(corp)        +1s,+1net   0.50   0.50   0.00     17.0      13
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.5926 margin=1.4936
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.69   0.69   0.00     42.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=18.0079 margin=18.0079
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.69   0.69   0.00     -3.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       1
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 19 steps, critical=0.00, service=0.69, reason=budget_exhausted
```
