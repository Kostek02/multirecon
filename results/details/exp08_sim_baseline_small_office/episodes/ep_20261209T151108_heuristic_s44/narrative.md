# Episode narrative: ep_20261209T151108_heuristic_s44

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.0 |
| 3 | service_scan(dmz) | 3 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(dmz) | 1 | 0.00 | R7 | cat=0.5 |
| 5 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.5 |
| 6 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.5 |
| 7 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.5 |
| 8 | host_discovery(user_lan) | 3 | 0.00 | R4 | cat=0.75 |
| 9 | pivot(files01) | 1 | 0.00 | R2 | cat=0.75 |
| 10 | service_scan(user_lan) | 3 | 0.00 | R3 | cat=0.75 |
| 11 | host_discovery(server_lan) | 1 | 1.00 | R4 | cat=0.75 |
| 12 | service_scan(server_lan) | 1 | 1.00 | R3 | cat=0.75 |
| 13 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151108_heuristic_s44  strategy=heuristic  seed=44  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.38   0.00   0.00     29.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.38   0.00   0.00     -5.0      36
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   3  service_scan(dmz)            +3s   0.38   0.38   0.00     12.0      33
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      32
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R7
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      30
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   6  service_scan(dmz)              —   0.50   0.38   0.00     -5.0      27
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   7  service_scan(dmz)            +1s   0.50   0.50   0.00      2.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(user_lan)     +3h   0.88   0.50   0.00     29.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   9  pivot(files01)             +1net   0.88   0.50   0.00     33.0      21
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  10  service_scan(user_lan)       +3s   0.88   0.88   0.00     12.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
  11  host_discovery(server_lan)     +1h   1.00   0.88   1.00      9.0      17 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  12  service_scan(server_lan)     +1s   1.00   1.00   1.00      2.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  13  stop                           —   1.00   1.00   1.00      0.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=2

Finished: 13 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 11
```
