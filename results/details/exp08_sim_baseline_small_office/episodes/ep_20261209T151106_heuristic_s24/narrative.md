# Episode narrative: ep_20261209T151106_heuristic_s24

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 24
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 5 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(user_lan) | 1 | 0.00 | R4 | cat=0.75 |
| 5 | pivot(files01) | 1 | 0.00 | R2 | cat=0.75 |
| 6 | service_scan(user_lan) | 5 | 0.00 | R3 | cat=0.75 |
| 7 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 8 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 9 | host_discovery(server_lan) | 1 | 1.00 | R4 | cat=0.75 |
| 10 | service_scan(server_lan) | 0 | 1.00 | R3 | redundant, cat=0.75 |
| 11 | service_scan(server_lan) | 1 | 1.00 | R3 | cat=0.75 |
| 12 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151106_heuristic_s24  strategy=heuristic  seed=24  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.38   0.00   0.00     29.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.38   0.00   0.00     33.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+4s   0.50   0.50   0.00     27.0      34
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(user_lan)     +1h   0.62   0.50   0.00      9.0      33
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.62   0.50   0.00     33.0      31
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   6  service_scan(user_lan)    +2h,+3s   0.88   0.88   0.00     32.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   8  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   9  host_discovery(server_lan)     +1h   1.00   0.88   1.00      9.0      25 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  10  service_scan(server_lan)       —   1.00   0.88   1.00     -5.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
  11  service_scan(server_lan)     +1s   1.00   1.00   1.00      2.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  12  stop                           —   1.00   1.00   1.00      0.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=3

Finished: 12 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 9
```
