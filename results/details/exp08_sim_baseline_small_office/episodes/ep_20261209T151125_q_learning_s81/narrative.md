# Episode narrative: ep_20261209T151125_q_learning_s81

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 81
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=69.2725 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=84.8416 | — |
| 3 | service_scan(user_lan) | 4 | 0.00 | Q margin=48.4684 | — |
| 4 | service_scan(user_lan) | 2 | 0.00 | Q margin=16.3407 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=38.9186 | — |
| 6 | service_scan(server_lan) | 2 | 1.00 | Q margin=8.1934 | — |
| 7 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T151125_q_learning_s81  strategy=q_learning  seed=81  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.50   0.50   0.00     57.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=91.5066 margin=84.8416
   3  service_scan(user_lan)    +2h,+2s   0.75   0.75   0.00     27.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=63.3859 margin=48.4684
      scan_duration_ms=0
   4  service_scan(user_lan)    +1h,+1s   0.88   0.88   0.00     12.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=16.3407 margin=16.3407
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.88   0.00     33.0      27
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=38.9186 margin=38.9186
   6  service_scan(server_lan)  +1h,+1s   1.00   1.00   1.00     12.0      24 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=8.1934 margin=8.1934
      scan_duration_ms=0
   7  stop                           —   1.00   1.00   1.00      0.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 7 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 6
```
