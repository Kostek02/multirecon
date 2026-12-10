# Episode narrative: ep_20261209T151137_dqn_s85

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 85
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.1314 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=5.935 | — |
| 4 | service_scan(user_lan) | 6 | 0.00 | Q margin=2.1143 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=4.5758 | — |
| 6 | service_scan(server_lan) | 0 | 0.00 | Q margin=1.9384 | redundant |
| 7 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.9456 | — |
| 8 | stop | 0 | 1.00 | Q margin=2.819 | — |

## ASCII summary

```
Episode: ep_20261209T151137_dqn_s85  strategy=dqn  seed=85  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      36
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      34
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(user_lan)    +3h,+3s   0.88   0.75   0.00     42.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.75   0.00     33.0      29
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(server_lan)       —   0.88   0.75   0.00     -5.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(server_lan)  +1h,+1s   1.00   0.88   1.00     12.0      23 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   8  stop                           —   1.00   0.88   1.00      0.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 8 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 7
```
