# Episode narrative: ep_20261209T150724_q_learning_s54

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 54
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=86.1424 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=53.7951 | — |
| 3 | subnet_discovery(sink) | 3 | 0.00 | Q margin=28.6543 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150724_q_learning_s54  strategy=q_learning  seed=54  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=135.7421 margin=86.1424
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=55.6292 margin=53.7951
   3  subnet_discovery(sink)       +3h   0.35   0.20   0.00     28.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=40.9843 margin=28.6543
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.40   0.20   0.00      9.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      17
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      14
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      11
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       4
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       2
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(dmz)            —   0.40   0.20   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 22 steps, critical=0.00, service=0.20, reason=budget_exhausted
```
