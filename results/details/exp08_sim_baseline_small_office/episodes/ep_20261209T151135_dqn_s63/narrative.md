# Episode narrative: ep_20261209T151135_dqn_s63

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 63
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.313 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=5.5957 | — |
| 4 | service_scan(user_lan) | 4 | 0.00 | Q margin=1.8632 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=1.7591 | — |
| 6 | host_discovery(user_lan) | 0 | 0.00 | Q margin=1.6994 | redundant |
| 7 | host_discovery(user_lan) | 1 | 0.00 | Q margin=1.7852 | — |
| 8 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.168 | — |
| 9 | service_scan(dmz) | 1 | 1.00 | Q margin=1.66 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.5288 | — |

## ASCII summary

```
Episode: ep_20261209T151135_dqn_s63  strategy=dqn  seed=63  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      36
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      34
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(user_lan)    +2h,+2s   0.75   0.62   0.00     27.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.75   0.62   0.00     33.0      29
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(user_lan)       —   0.75   0.62   0.00     -3.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(user_lan)     +1h   0.88   0.62   0.00      9.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  service_scan(server_lan)  +1h,+1s   1.00   0.75   1.00     12.0      24 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   9  service_scan(dmz)            +1s   1.00   0.88   1.00      2.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  stop                           —   1.00   0.88   1.00      0.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 10 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 8
```
