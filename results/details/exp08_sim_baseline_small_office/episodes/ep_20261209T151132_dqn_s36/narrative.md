# Episode narrative: ep_20261209T151132_dqn_s36

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=1.8962 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=1.7392 | redundant |
| 3 | service_scan(dmz) | 6 | 0.00 | Q margin=1.7306 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=7.4884 | — |
| 5 | service_scan(user_lan) | 4 | 0.00 | Q margin=2.2606 | — |
| 6 | pivot(files01) | 1 | 0.00 | Q margin=2.23 | — |
| 7 | host_discovery(user_lan) | 1 | 0.00 | Q margin=0.8103 | — |
| 8 | service_scan(server_lan) | 0 | 0.00 | Q margin=1.9699 | redundant |
| 9 | service_scan(server_lan) | 2 | 1.00 | Q margin=2.007 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.4899 | — |

## ASCII summary

```
Episode: ep_20261209T151132_dqn_s36  strategy=dqn  seed=36  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.12   0.12   0.00     12.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.12   0.12   0.00     -5.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +3h,+3s   0.50   0.50   0.00     42.0      31
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      29
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(user_lan)    +2h,+2s   0.75   0.75   0.00     27.0      26
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.75   0.75   0.00     33.0      24
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  host_discovery(user_lan)     +1h   0.88   0.75   0.00      9.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  service_scan(server_lan)       —   0.88   0.75   0.00     -5.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(server_lan)  +1h,+1s   1.00   0.88   1.00     12.0      17 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  10  stop                           —   1.00   0.88   1.00      0.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 10 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 9
```
