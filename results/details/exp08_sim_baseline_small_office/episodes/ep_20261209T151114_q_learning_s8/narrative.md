# Episode narrative: ep_20261209T151114_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 8
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=43.0333 | — |
| 3 | service_scan(user_lan) | 6 | 0.00 | Q margin=36.079 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=12.5901 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=19.7734 | — |
| 6 | host_discovery(server_lan) | 0 | 0.00 | Q margin=4.2702 | redundant |
| 7 | host_discovery(server_lan) | 1 | 1.00 | Q margin=0.0 | — |
| 8 | service_scan(dmz) | 1 | 1.00 | Q margin=0.2 | — |
| 9 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T151114_q_learning_s8  strategy=q_learning  seed=8  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.38   0.38   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=49.5049 margin=43.0333
   3  service_scan(user_lan)    +3h,+3s   0.75   0.75   0.00     42.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=36.879 margin=36.079
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.88   0.75   0.00      9.0      31
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=12.5901 margin=12.5901
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.75   0.00     33.0      29
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=19.7734 margin=19.7734
   6  host_discovery(server_lan)       —   0.88   0.75   0.00     -3.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.2702 margin=4.2702
      scan_duration_ms=0
   7  host_discovery(server_lan)     +1h   1.00   0.75   1.00      9.0      27 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  service_scan(dmz)            +1s   1.00   0.88   1.00      2.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.2 margin=0.2
      scan_duration_ms=0
   9  stop                           —   1.00   0.88   1.00      0.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2
      q_learning: Q=0.0 margin=0.0

Finished: 9 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 7
```
