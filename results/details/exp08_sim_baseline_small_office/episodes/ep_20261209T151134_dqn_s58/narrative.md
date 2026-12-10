# Episode narrative: ep_20261209T151134_dqn_s58

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 58
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.1314 | redundant |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0626 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=5.9904 | — |
| 5 | service_scan(user_lan) | 6 | 0.00 | Q margin=2.1217 | — |
| 6 | pivot(files01) | 1 | 0.00 | Q margin=4.5857 | — |
| 7 | service_scan(server_lan) | 0 | 0.00 | Q margin=1.9182 | redundant |
| 8 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.9255 | — |
| 9 | stop | 0 | 1.00 | Q margin=2.8101 | — |

## ASCII summary

```
Episode: ep_20261209T151134_dqn_s58  strategy=dqn  seed=58  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  host_discovery(dmz)            —   0.38   0.38   0.00     -3.0      36
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      33
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(user_lan)    +3h,+3s   0.88   0.75   0.00     42.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.88   0.75   0.00     33.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(server_lan)       —   0.88   0.75   0.00     -5.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(server_lan)  +1h,+1s   1.00   0.88   1.00     12.0      22 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   9  stop                           —   1.00   0.88   1.00      0.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 9 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 8
```
