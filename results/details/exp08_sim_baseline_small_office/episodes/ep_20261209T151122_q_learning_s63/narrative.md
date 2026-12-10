# Episode narrative: ep_20261209T151122_q_learning_s63

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 63
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=65.0598 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=80.7637 | — |
| 4 | service_scan(user_lan) | 4 | 0.00 | Q margin=54.4802 | — |
| 5 | host_discovery(user_lan) | 0 | 0.00 | Q margin=4.4469 | redundant |
| 6 | pivot(files01) | 1 | 0.00 | Q margin=9.3063 | — |
| 7 | service_scan(user_lan) | 2 | 0.00 | Q margin=3.8307 | — |
| 8 | subnet_discovery(server_lan) | 0 | 0.00 | Q margin=4.1372 | redundant |
| 9 | service_scan(server_lan) | 2 | 1.00 | Q margin=4.9141 | — |
| 10 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T151122_q_learning_s63  strategy=q_learning  seed=63  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=66.581 margin=65.0598
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      32
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=82.6545 margin=80.7637
   4  service_scan(user_lan)    +2h,+2s   0.75   0.75   0.00     27.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=57.8002 margin=54.4802
      scan_duration_ms=0
   5  host_discovery(user_lan)       —   0.75   0.75   0.00     -3.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.4469 margin=4.4469
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.75   0.75   0.00     33.0      26
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=9.3063 margin=9.3063
   7  service_scan(user_lan)    +1h,+1s   0.88   0.88   0.00     12.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=3.8307 margin=3.8307
      scan_duration_ms=0
   8  subnet_discovery(server_lan)       —   0.88   0.88   0.00     -4.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.1372 margin=4.1372
      scan_duration_ms=0
   9  service_scan(server_lan)  +1h,+1s   1.00   1.00   1.00     12.0      18 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=4.9141 margin=4.9141
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 9
```
