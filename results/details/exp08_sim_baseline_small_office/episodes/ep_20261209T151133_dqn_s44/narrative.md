# Episode narrative: ep_20261209T151133_dqn_s44

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | host_discovery(dmz) | 0 | 0.00 | Q margin=3.313 | redundant |
| 3 | host_discovery(dmz) | 0 | 0.00 | Q margin=3.3114 | redundant |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.3097 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=5.7256 | — |
| 6 | service_scan(user_lan) | 4 | 0.00 | Q margin=1.8767 | — |
| 7 | pivot(files01) | 1 | 0.00 | Q margin=1.7008 | — |
| 8 | host_discovery(user_lan) | 1 | 0.00 | Q margin=1.8722 | — |
| 9 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.156 | — |
| 10 | service_scan(dmz) | 1 | 1.00 | Q margin=1.6642 | — |
| 11 | stop | 0 | 1.00 | Q margin=2.5035 | — |

## ASCII summary

```
Episode: ep_20261209T151133_dqn_s44  strategy=dqn  seed=44  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  host_discovery(dmz)            —   0.38   0.38   0.00     -3.0      36
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  host_discovery(dmz)            —   0.38   0.38   0.00     -3.0      35
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      32
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(user_lan)    +2h,+2s   0.75   0.62   0.00     27.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   7  pivot(files01)             +1net   0.75   0.62   0.00     33.0      27
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   8  host_discovery(user_lan)     +1h   0.88   0.62   0.00      9.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  service_scan(server_lan)  +1h,+1s   1.00   0.75   1.00     12.0      23 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  10  service_scan(dmz)            +1s   1.00   0.88   1.00      2.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  stop                           —   1.00   0.88   1.00      0.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 11 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 9
```
