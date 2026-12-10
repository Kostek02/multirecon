# Episode narrative: ep_20261209T150527_q_learning_s88

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 88
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=127.5429 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 4 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 5 | service_scan(sink) | 4 | 0.00 | Q margin=111.8594 | — |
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

## ASCII summary

```
Episode: ep_20261209T150527_q_learning_s88  strategy=q_learning  seed=88  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.20   0.20   0.00     -5.0      20
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      17
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   4  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      15
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   5  service_scan(sink)        +2h,+2s   0.35   0.35   0.00     27.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0      11
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       4
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       2
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 17 steps, critical=0.00, service=0.35, reason=budget_exhausted
```
