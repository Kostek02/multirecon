# Episode narrative: ep_20261209T151134_dqn_s59

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=1.8962 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=1.6414 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=7.2577 | — |
| 4 | service_scan(user_lan) | 6 | 0.00 | Q margin=2.2368 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=5.3206 | — |
| 6 | service_scan(server_lan) | 0 | 0.00 | Q margin=1.7569 | redundant |
| 7 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.7511 | — |
| 8 | stop | 0 | 1.00 | Q margin=3.108 | — |

## ASCII summary

```
Episode: ep_20261209T151134_dqn_s59  strategy=dqn  seed=59  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.25   0.25   0.00     27.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      32
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(user_lan)    +3h,+3s   0.88   0.88   0.00     42.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.88   0.00     33.0      27
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(server_lan)       —   0.88   0.88   0.00     -5.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(server_lan)  +1h,+1s   1.00   1.00   1.00     12.0      21 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   8  stop                           —   1.00   1.00   1.00      0.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 8 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
