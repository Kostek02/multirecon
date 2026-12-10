# Episode narrative: ep_20261209T151130_dqn_s17

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.313 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=5.5957 | — |
| 4 | service_scan(user_lan) | 4 | 0.00 | Q margin=1.8632 | — |
| 5 | service_scan(user_lan) | 0 | 0.00 | Q margin=2.8239 | redundant |
| 6 | service_scan(user_lan) | 2 | 0.00 | Q margin=2.8969 | — |
| 7 | pivot(files01) | 1 | 0.00 | Q margin=5.2913 | — |
| 8 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.2462 | — |
| 9 | service_scan(dmz) | 1 | 1.00 | Q margin=0.2746 | — |
| 10 | stop | 0 | 1.00 | Q margin=3.0908 | — |

## ASCII summary

```
Episode: ep_20261209T151130_dqn_s17  strategy=dqn  seed=17  backend=stochastic_fixture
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
   5  service_scan(user_lan)         —   0.75   0.62   0.00     -5.0      28
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(user_lan)    +1h,+1s   0.88   0.75   0.00     12.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  pivot(files01)             +1net   0.88   0.75   0.00     33.0      23
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(server_lan)  +1h,+1s   1.00   0.88   1.00     12.0      20 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   9  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 8
```
