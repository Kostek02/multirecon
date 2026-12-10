# Episode narrative: ep_20261209T151137_dqn_s91

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 91
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8962 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=5.7676 | — |
| 3 | service_scan(user_lan) | 6 | 0.00 | Q margin=2.3221 | — |
| 4 | pivot(files01) | 1 | 0.00 | Q margin=3.684 | — |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.1674 | — |
| 6 | service_scan(server_lan) | 0 | 0.00 | Q margin=1.1575 | redundant |
| 7 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.1705 | — |
| 8 | service_scan(dmz) | 0 | 1.00 | Q margin=1.1524 | redundant |
| 9 | service_scan(dmz) | 0 | 1.00 | Q margin=1.0158 | redundant |
| 10 | service_scan(dmz) | 1 | 1.00 | Q margin=0.8791 | — |
| 11 | stop | 0 | 1.00 | Q margin=3.0742 | — |

## ASCII summary

```
Episode: ep_20261209T151137_dqn_s91  strategy=dqn  seed=91  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=2
   2  pivot(jump01)              +1net   0.38   0.38   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(user_lan)    +3h,+3s   0.75   0.75   0.00     42.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  pivot(files01)             +1net   0.75   0.75   0.00     33.0      30
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(dmz)          +1h   0.88   0.75   0.00      9.0      29
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  service_scan(server_lan)       —   0.88   0.75   0.00     -5.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(server_lan)  +1h,+1s   1.00   0.88   1.00     12.0      23 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   8  service_scan(dmz)              —   1.00   0.88   1.00     -5.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(dmz)              —   1.00   0.88   1.00     -5.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  stop                           —   1.00   1.00   1.00      0.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=4

Finished: 11 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
